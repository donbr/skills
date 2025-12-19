#!/usr/bin/env python3
"""
Generate SKILLS_MAP.md - A semantic routing index for the Agent Skills repository.

This script scans all markdown files in the repository, extracts their headings,
and generates a hierarchical map designed for easy navigation by LLMs.

Usage:
    python scripts/generate_skills_map.py

The output is written to SKILLS_MAP.md in the repository root.
"""

import os
import re
from datetime import datetime, timezone
from pathlib import Path
from typing import NamedTuple


class Heading(NamedTuple):
    level: int
    text: str
    line_number: int


class DocumentInfo(NamedTuple):
    path: str
    headings: list[Heading]
    description: str | None
    name: str | None


def extract_yaml_frontmatter(content: str) -> tuple[dict, str]:
    """Extract YAML frontmatter from markdown content."""
    if not content.startswith("---"):
        return {}, content

    parts = content.split("---", 2)
    if len(parts) < 3:
        return {}, content

    frontmatter_text = parts[1].strip()
    body = parts[2].strip()

    # Simple YAML parsing for name and description
    frontmatter = {}
    for line in frontmatter_text.split("\n"):
        if ":" in line:
            key, value = line.split(":", 1)
            key = key.strip()
            value = value.strip().strip('"').strip("'")
            frontmatter[key] = value

    return frontmatter, body


def extract_headings(content: str) -> list[Heading]:
    """Extract all markdown headings from content."""
    headings = []
    lines = content.split("\n")

    for i, line in enumerate(lines, 1):
        match = re.match(r"^(#{1,6})\s+(.+)$", line)
        if match:
            level = len(match.group(1))
            text = match.group(2).strip()
            headings.append(Heading(level=level, text=text, line_number=i))

    return headings


def parse_markdown_file(filepath: Path) -> DocumentInfo | None:
    """Parse a markdown file and extract its metadata and headings."""
    try:
        content = filepath.read_text(encoding="utf-8")
    except Exception:
        return None

    frontmatter, body = extract_yaml_frontmatter(content)
    headings = extract_headings(body)

    return DocumentInfo(
        path=str(filepath),
        headings=headings,
        description=frontmatter.get("description"),
        name=frontmatter.get("name"),
    )


def get_instructional_description(doc: DocumentInfo) -> str:
    """Generate an instructional description for the document."""
    if doc.description:
        return doc.description

    # Try to infer from first heading or filename
    if doc.headings:
        return f"Documentation about {doc.headings[0].text}"

    filename = Path(doc.path).stem
    return f"Documentation: {filename}"


def categorize_documents(docs: list[DocumentInfo]) -> dict[str, list[DocumentInfo]]:
    """Categorize documents by their location in the repository."""
    categories = {
        "Specification": [],
        "Document Skills": [],
        "Creative & Design Skills": [],
        "Development & Technical Skills": [],
        "Enterprise & Communication Skills": [],
        "Templates & Configuration": [],
        "Other": [],
    }

    # Define skill categorizations
    document_skills = {"xlsx", "docx", "pptx", "pdf"}
    creative_skills = {
        "algorithmic-art", "canvas-design", "frontend-design",
        "brand-guidelines", "theme-factory", "slack-gif-creator"
    }
    technical_skills = {
        "mcp-builder", "skill-creator", "web-artifacts-builder", "webapp-testing"
    }
    enterprise_skills = {"internal-comms", "doc-coauthoring"}

    for doc in docs:
        path = Path(doc.path)
        parts = path.parts

        if "spec" in parts:
            categories["Specification"].append(doc)
        elif "template" in parts:
            categories["Templates & Configuration"].append(doc)
        elif "skills" in parts:
            # Get skill name from path
            skill_name = doc.name or path.parent.name

            if skill_name in document_skills:
                categories["Document Skills"].append(doc)
            elif skill_name in creative_skills:
                categories["Creative & Design Skills"].append(doc)
            elif skill_name in technical_skills:
                categories["Development & Technical Skills"].append(doc)
            elif skill_name in enterprise_skills:
                categories["Enterprise & Communication Skills"].append(doc)
            else:
                categories["Other"].append(doc)
        elif path.name in ("README.md", "marketplace.json"):
            categories["Templates & Configuration"].append(doc)
        else:
            categories["Other"].append(doc)

    return categories


def format_heading_tree(headings: list[Heading], max_depth: int = 3) -> list[str]:
    """Format headings as a nested bullet list."""
    lines = []
    for h in headings:
        if h.level <= max_depth:
            indent = "  " * (h.level - 1)
            lines.append(f"{indent}- {h.text}")
    return lines


def generate_map(repo_root: Path) -> str:
    """Generate the complete skills map markdown."""
    timestamp = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC")

    # Find all markdown files
    md_files = []
    for pattern in ["**/*.md"]:
        md_files.extend(repo_root.glob(pattern))

    # Filter out generated files and hidden directories
    md_files = [
        f for f in md_files
        if not any(part.startswith(".") for part in f.parts)
        and f.name != "SKILLS_MAP.md"
        and f.name != "THIRD_PARTY_NOTICES.md"
        and "node_modules" not in str(f)
    ]

    # Parse all documents
    docs = []
    for filepath in md_files:
        doc = parse_markdown_file(filepath)
        if doc:
            # Convert to relative path
            rel_path = filepath.relative_to(repo_root)
            docs.append(DocumentInfo(
                path=str(rel_path),
                headings=doc.headings,
                description=doc.description,
                name=doc.name,
            ))

    # Categorize documents
    categories = categorize_documents(docs)

    # Build the map
    output_lines = [
        "# Agent Skills Documentation Map",
        "",
        "A semantic routing index for navigating the Anthropic Agent Skills repository.",
        "This lightweight map enables agents to quickly identify and retrieve only the context they need.",
        "",
        "> **Note**: This file is auto-generated. Do not edit manually.",
        f"> **Last updated**: {timestamp}",
        "",
        "---",
        "",
        "## Document Structure",
        "",
        "This map uses a hierarchical structure:",
        "- `##` marks documentation groups (e.g., 'Specification')",
        "- `###` marks individual documentation pages",
        "- Nested bullets show the heading structure within each page",
        "- Each page title links to the full documentation",
        "",
        "---",
        "",
    ]

    # Add each category
    for category_name, category_docs in categories.items():
        if not category_docs:
            continue

        output_lines.append(f"## {category_name}")
        output_lines.append("")

        # Sort docs by path
        category_docs.sort(key=lambda d: d.path)

        for doc in category_docs:
            # Document title
            display_name = doc.name or Path(doc.path).stem
            output_lines.append(f"### [{display_name}]({doc.path})")
            output_lines.append("")

            # Instructional description
            desc = get_instructional_description(doc)
            # Truncate long descriptions
            if len(desc) > 200:
                desc = desc[:197] + "..."
            output_lines.append(f"**Use this when**: {desc}")
            output_lines.append("")

            # Heading tree (limited depth)
            if doc.headings:
                heading_tree = format_heading_tree(doc.headings, max_depth=2)
                if heading_tree:
                    output_lines.append("**Contents**:")
                    output_lines.extend(heading_tree[:10])  # Limit to first 10
                    if len(heading_tree) > 10:
                        output_lines.append(f"  - ... and {len(heading_tree) - 10} more sections")
                    output_lines.append("")

        output_lines.append("---")
        output_lines.append("")

    # Add quick reference table
    output_lines.extend([
        "## Quick Reference: Skill Selection by User Intent",
        "",
        "| User Says... | Load This Skill |",
        "|--------------|-----------------|",
        '| "Create a spreadsheet" / "Excel" / "formulas" | `xlsx` |',
        '| "Word document" / "tracked changes" | `docx` |',
        '| "PowerPoint" / "slides" / "presentation" | `pptx` |',
        '| "PDF" / "extract text" / "fill form" | `pdf` |',
        '| "Generative art" / "p5.js" / "flow field" | `algorithmic-art` |',
        '| "Design" / "poster" / "visual art" | `canvas-design` |',
        '| "Web UI" / "landing page" / "React component" | `frontend-design` |',
        '| "Anthropic brand" / "brand colors" | `brand-guidelines` |',
        '| "Theme" / "styling" / "apply colors" | `theme-factory` |',
        '| "GIF for Slack" / "animated emoji" | `slack-gif-creator` |',
        '| "MCP server" / "tool integration" | `mcp-builder` |',
        '| "Create a skill" / "new skill" | `skill-creator` |',
        '| "Complex artifact" / "shadcn" | `web-artifacts-builder` |',
        '| "Test webapp" / "Playwright" / "screenshot" | `webapp-testing` |',
        '| "Status update" / "newsletter" / "3P" | `internal-comms` |',
        '| "Write a doc" / "proposal" / "spec" | `doc-coauthoring` |',
        "",
        "---",
        "",
        "*This map follows the Semantic Routing pattern: a lightweight index that enables targeted retrieval instead of context window flooding.*",
    ])

    return "\n".join(output_lines)


def main():
    # Determine repo root (script is in scripts/)
    script_dir = Path(__file__).parent
    repo_root = script_dir.parent

    # Generate the map
    map_content = generate_map(repo_root)

    # Write to file
    output_path = repo_root / "SKILLS_MAP.md"
    output_path.write_text(map_content, encoding="utf-8")

    print(f"Generated {output_path}")


if __name__ == "__main__":
    main()
