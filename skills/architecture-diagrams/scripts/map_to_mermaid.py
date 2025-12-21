#!/usr/bin/env python3
"""
Convert a documentation map (like SKILLS_MAP.md) to Mermaid diagrams.

Usage:
    python map_to_mermaid.py SKILLS_MAP.md --type hierarchy
    python map_to_mermaid.py SKILLS_MAP.md --type dependencies --output deps.md
    python map_to_mermaid.py SKILLS_MAP.md --type components --direction LR
"""

import argparse
import re
import sys
from pathlib import Path
from typing import NamedTuple


class Category(NamedTuple):
    name: str
    items: list[str]


class MapDocument(NamedTuple):
    name: str
    path: str
    category: str


def parse_map(content: str) -> tuple[list[Category], list[MapDocument]]:
    """Parse a SKILLS_MAP.md file and extract categories and documents."""
    categories = []
    documents = []
    current_category = None
    current_items = []

    lines = content.split("\n")

    for line in lines:
        # Match category headers (## Something)
        cat_match = re.match(r"^## (.+)$", line)
        if cat_match:
            # Save previous category
            if current_category and current_items:
                categories.append(Category(name=current_category, items=current_items))
            current_category = cat_match.group(1).strip()
            current_items = []
            continue

        # Match document entries (### [name](path))
        doc_match = re.match(r"^### \[([^\]]+)\]\(([^)]+)\)", line)
        if doc_match and current_category:
            name = doc_match.group(1)
            path = doc_match.group(2)
            current_items.append(name)
            documents.append(MapDocument(
                name=name,
                path=path,
                category=current_category
            ))

    # Don't forget the last category
    if current_category and current_items:
        categories.append(Category(name=current_category, items=current_items))

    return categories, documents


def sanitize_id(name: str) -> str:
    """Convert a name to a valid Mermaid node ID."""
    # Replace special characters with underscores
    sanitized = re.sub(r"[^a-zA-Z0-9]", "_", name)
    # Ensure it starts with a letter
    if sanitized and sanitized[0].isdigit():
        sanitized = "n_" + sanitized
    return sanitized or "node"


def generate_hierarchy(categories: list[Category], direction: str = "TB") -> str:
    """Generate a hierarchy diagram showing categories and their items."""
    lines = [f"graph {direction}"]
    lines.append("    Root[Agent Skills]")

    for cat in categories:
        if cat.name in ("Document Structure", "Quick Reference: Skill Selection by User Intent"):
            continue  # Skip meta sections

        cat_id = sanitize_id(cat.name)
        lines.append(f"    Root --> {cat_id}[{cat.name}]")

        for item in cat.items[:8]:  # Limit items to avoid clutter
            item_id = sanitize_id(f"{cat.name}_{item}")
            lines.append(f"    {cat_id} --> {item_id}[{item}]")

        if len(cat.items) > 8:
            more_id = sanitize_id(f"{cat.name}_more")
            lines.append(f"    {cat_id} --> {more_id}[+{len(cat.items) - 8} more]")

    return "\n".join(lines)


def generate_components(categories: list[Category], direction: str = "TB") -> str:
    """Generate a component diagram with subgraphs for each category."""
    lines = [f"graph {direction}"]

    for cat in categories:
        if cat.name in ("Document Structure", "Quick Reference: Skill Selection by User Intent"):
            continue

        cat_id = sanitize_id(cat.name)
        lines.append(f"    subgraph {cat_id}[\"{cat.name}\"]")

        for item in cat.items:
            item_id = sanitize_id(item)
            lines.append(f"        {item_id}[{item}]")

        lines.append("    end")
        lines.append("")

    return "\n".join(lines)


def generate_dependencies(documents: list[MapDocument], direction: str = "LR") -> str:
    """Generate a dependency diagram based on file paths."""
    lines = [f"graph {direction}"]

    # Group by parent directory to infer dependencies
    skill_files: dict[str, list[str]] = {}

    for doc in documents:
        path = Path(doc.path)
        parts = path.parts

        if len(parts) >= 2 and parts[0] == "skills":
            skill_name = parts[1]
            if skill_name not in skill_files:
                skill_files[skill_name] = []
            if doc.name != skill_name:  # Don't add self-reference
                skill_files[skill_name].append(doc.name)

    # Generate edges for skills with supporting files
    for skill, files in skill_files.items():
        skill_id = sanitize_id(skill)
        lines.append(f"    {skill_id}[{skill}]")
        for f in files:
            file_id = sanitize_id(f"{skill}_{f}")
            lines.append(f"    {skill_id} --> {file_id}[{f}]")

    return "\n".join(lines)


def generate_flow(direction: str = "LR") -> str:
    """Generate a semantic routing flow diagram."""
    return f"""flowchart {direction}
    A[User Request] --> B{{Semantic Router}}
    B --> |"1. Read"| C[SKILLS_MAP.md]
    C --> D{{Identify Target}}
    D --> |"2. Match"| E[Select Skill]
    E --> |"3. Load"| F[SKILL.md]
    F --> G[Execute Task]
    G --> H[Return Result]

    style C fill:#e3f2fd
    style F fill:#e8f5e9
"""


def wrap_in_markdown(mermaid_code: str, title: str | None = None) -> str:
    """Wrap Mermaid code in a markdown code block."""
    lines = []
    if title:
        lines.append(f"# {title}")
        lines.append("")
    lines.append("```mermaid")
    lines.append(mermaid_code)
    lines.append("```")
    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(
        description="Convert a documentation map to Mermaid diagrams"
    )
    parser.add_argument("input", help="Path to SKILLS_MAP.md or similar file")
    parser.add_argument(
        "--type",
        choices=["hierarchy", "components", "dependencies", "flow"],
        default="hierarchy",
        help="Type of diagram to generate"
    )
    parser.add_argument(
        "--direction",
        choices=["TB", "LR", "BT", "RL"],
        default="TB",
        help="Diagram direction (TB=top-bottom, LR=left-right)"
    )
    parser.add_argument(
        "--output",
        help="Output file path (default: stdout)"
    )
    parser.add_argument(
        "--raw",
        action="store_true",
        help="Output raw Mermaid code without markdown wrapper"
    )

    args = parser.parse_args()

    # Read input file
    input_path = Path(args.input)
    if not input_path.exists():
        print(f"Error: File not found: {args.input}", file=sys.stderr)
        sys.exit(1)

    content = input_path.read_text(encoding="utf-8")
    categories, documents = parse_map(content)

    # Generate diagram
    if args.type == "hierarchy":
        diagram = generate_hierarchy(categories, args.direction)
        title = "Skills Hierarchy"
    elif args.type == "components":
        diagram = generate_components(categories, args.direction)
        title = "Skills Components"
    elif args.type == "dependencies":
        diagram = generate_dependencies(documents, args.direction)
        title = "Skills Dependencies"
    elif args.type == "flow":
        diagram = generate_flow(args.direction)
        title = "Semantic Routing Flow"
    else:
        print(f"Error: Unknown diagram type: {args.type}", file=sys.stderr)
        sys.exit(1)

    # Format output
    if args.raw:
        output = diagram
    else:
        output = wrap_in_markdown(diagram, title)

    # Write output
    if args.output:
        Path(args.output).write_text(output, encoding="utf-8")
        print(f"Generated {args.output}")
    else:
        print(output)


if __name__ == "__main__":
    main()
