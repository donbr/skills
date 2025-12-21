# Agent Skills Documentation Map

A semantic routing index for navigating the Anthropic Agent Skills repository.
This lightweight map enables agents to quickly identify and retrieve only the context they need.

> **Note**: This file is auto-generated. Do not edit manually.
> **Last updated**: 2025-12-19 06:45:53 UTC

---

## Document Structure

This map uses a hierarchical structure:
- `##` marks documentation groups (e.g., 'Specification')
- `###` marks individual documentation pages
- Nested bullets show the heading structure within each page
- Each page title links to the full documentation

---

## Specification

### [agent-skills-spec](spec/agent-skills-spec.md)

**Use this when**: Documentation about Agent Skills Spec

**Contents**:
- Agent Skills Spec
  - Guides
- Version History

### [skill-authoring](spec/skill-authoring.md)

**Use this when**: Documentation about Skill Authoring Guide

**Contents**:
- Skill Authoring Guide
  - Skill Folder Layout
  - The SKILL.md File

### [skill-client-integration](spec/skill-client-integration.md)

**Use this when**: Documentation about Skill Client Integration Guide

**Contents**:
- Skill Client Integration Guide
  - Skill Installation
  - Including Skills in the Agent's System Prompt

---

## Document Skills

### [docx](skills/docx/SKILL.md)

**Use this when**: Comprehensive document creation, editing, and analysis with support for tracked changes, comments, formatting preservation, and text extraction. When Claude needs to work with professional document...

**Contents**:
- DOCX creation, editing, and analysis
  - Overview
  - Workflow Decision Tree
  - Reading and analyzing content
- Convert document to markdown with tracked changes
- Options: --track-changes=accept/reject/all
  - Creating a new Word document
  - Editing an existing Word document
  - Redlining workflow for document review
- BAD - Replaces entire sentence
  - ... and 4 more sections

### [docx-js](skills/docx/docx-js.md)

**Use this when**: Documentation about DOCX Library Tutorial

**Contents**:
- DOCX Library Tutorial
  - Setup
  - Text & Formatting
  - Styles & Professional Formatting
  - Lists (ALWAYS USE PROPER LISTS - NEVER USE UNICODE BULLETS)
  - Tables
  - Links & Navigation
  - Images & Media
  - Page Breaks
  - Headers/Footers & Page Setup
  - ... and 3 more sections

### [ooxml](skills/docx/ooxml.md)

**Use this when**: Documentation about Office Open XML Technical Reference

**Contents**:
- Office Open XML Technical Reference
  - Technical Guidelines
  - Document Content Patterns
  - File Updates
  - Document Library (Python)
- Search for document.py to locate the skill root
- Note: /mnt/skills is used here as an example; check your context for the actual location
- Example output: /mnt/skills/docx/scripts/document.py
- Skill root is: /mnt/skills/docx
- Basic initialization (automatically creates temp copy and sets up infrastructure)
  - ... and 55 more sections

### [pdf](skills/pdf/SKILL.md)

**Use this when**: Comprehensive PDF manipulation toolkit for extracting text and tables, creating new PDFs, merging/splitting documents, and handling forms. When Claude needs to fill in a PDF form or programmaticall...

**Contents**:
- PDF Processing Guide
  - Overview
  - Quick Start
- Read a PDF
- Extract text
  - Python Libraries
- Combine all tables
- Add text
- Add a line
- Save
  - ... and 25 more sections

### [forms](skills/pdf/forms.md)

**Use this when**: Documentation about Fillable fields

**Contents**:
- Fillable fields
- Non-fillable fields
  - Step 1: Visual Analysis (REQUIRED)

### [reference](skills/pdf/reference.md)

**Use this when**: Documentation about PDF Processing Advanced Reference

**Contents**:
- PDF Processing Advanced Reference
  - pypdfium2 Library (Apache/BSD License)
- Load PDF
- Render page to image
- Convert to PIL Image
- Process multiple pages
  - JavaScript Libraries
  - Advanced Command-Line Operations
- Extract text with bounding box coordinates (essential for structured data)
- The XML output contains precise coordinates for each text element
  - ... and 31 more sections

### [pptx](skills/pptx/SKILL.md)

**Use this when**: Presentation creation, editing, and analysis. When Claude needs to work with presentations (.pptx files) for: (1) Creating new presentations, (2) Modifying or editing content, (3) Working with layo...

**Contents**:
- PPTX creation, editing, and analysis
  - Overview
  - Reading and analyzing content
- Convert document to markdown
  - Creating a new PowerPoint presentation **without a template**
  - Editing an existing PowerPoint presentation
  - Creating a new PowerPoint presentation **using a template**
  - Creating Thumbnail Grids
- Basic usage
- Combine options: custom name, columns
  - ... and 3 more sections

### [html2pptx](skills/pptx/html2pptx.md)

**Use this when**: Documentation about HTML to PowerPoint Guide

**Contents**:
- HTML to PowerPoint Guide
  - Table of Contents
  - Creating HTML Slides
  - Using the html2pptx Library
  - Using PptxGenJS

### [ooxml](skills/pptx/ooxml.md)

**Use this when**: Documentation about Office Open XML Technical Reference for PowerPoint

**Contents**:
- Office Open XML Technical Reference for PowerPoint
  - Technical Guidelines
  - Presentation Structure
  - File Updates
  - Slide Operations
  - Common Errors to Avoid
  - Validation Checklist for Template-Based Presentations

### [xlsx](skills/xlsx/SKILL.md)

**Use this when**: Comprehensive spreadsheet creation, editing, and analysis with support for formulas, formatting, data analysis, and visualization. When Claude needs to work with spreadsheets (.xlsx, .xlsm, .csv, ....

**Contents**:
- Requirements for Outputs
  - All Excel files
  - Financial models
- XLSX creation, editing, and analysis
  - Overview
  - Important Requirements
  - Reading and analyzing data
- Read Excel
- Analyze
- Write Excel
  - ... and 23 more sections

---

## Creative & Design Skills

### [algorithmic-art](skills/algorithmic-art/SKILL.md)

**Use this when**: Creating algorithmic art using p5.js with seeded randomness and interactive parameter exploration. Use this when users request creating art using code, generative art, algorithmic art, flow fields,...

**Contents**:
  - ALGORITHMIC PHILOSOPHY CREATION
  - DEDUCING THE CONCEPTUAL SEED
  - P5.JS IMPLEMENTATION
  - INTERACTIVE ARTIFACT CREATION
  - VARIATIONS & EXPLORATION
  - THE CREATIVE PROCESS
  - RESOURCES

### [brand-guidelines](skills/brand-guidelines/SKILL.md)

**Use this when**: Applies Anthropic's official brand colors and typography to any sort of artifact that may benefit from having Anthropic's look-and-feel. Use it when brand colors or style guidelines, visual formatt...

**Contents**:
- Anthropic Brand Styling
  - Overview
  - Brand Guidelines
  - Features
  - Technical Details

### [canvas-design](skills/canvas-design/SKILL.md)

**Use this when**: Create beautiful visual art in .png and .pdf documents using design philosophy. You should use this skill when the user asks to create a poster, piece of art, design, or other static piece. Create ...

**Contents**:
  - DESIGN PHILOSOPHY CREATION
  - DEDUCING THE SUBTLE REFERENCE
  - CANVAS CREATION
  - FINAL STEP
  - MULTI-PAGE OPTION

### [frontend-design](skills/frontend-design/SKILL.md)

**Use this when**: Create distinctive, production-grade frontend interfaces with high design quality. Use this skill when the user asks to build web components, pages, artifacts, posters, or applications (examples in...

**Contents**:
  - Design Thinking
  - Frontend Aesthetics Guidelines

### [slack-gif-creator](skills/slack-gif-creator/SKILL.md)

**Use this when**: Knowledge and utilities for creating animated GIFs optimized for Slack. Provides constraints, validation tools, and animation concepts. Use when users request animated GIFs for Slack like "make me ...

**Contents**:
- Slack GIF Creator
  - Slack Requirements
  - Core Workflow
- 1. Create builder
- 2. Generate frames
- 3. Save with optimization
  - Drawing Graphics
- Use directly, or just as reference for colors/style
- Circles/ovals
- Stars, triangles, any polygon
  - ... and 14 more sections

### [theme-factory](skills/theme-factory/SKILL.md)

**Use this when**: Toolkit for styling artifacts with a theme. These artifacts can be slides, docs, reportings, HTML landing pages, etc. There are 10 pre-set themes with colors/fonts that you can apply to any artifac...

**Contents**:
- Theme Factory Skill
  - Purpose
  - Usage Instructions
  - Themes Available
  - Theme Details
  - Application Process
  - Create your Own Theme

---

## Development & Technical Skills

### [mcp-builder](skills/mcp-builder/SKILL.md)

**Use this when**: Guide for creating high-quality MCP (Model Context Protocol) servers that enable LLMs to interact with external services through well-designed tools. Use when building MCP servers to integrate exte...

**Contents**:
- MCP Server Development Guide
  - Overview
- Process
  - 🚀 High-Level Workflow
- Reference Files
  - 📚 Documentation Library

### [skill-creator](skills/skill-creator/SKILL.md)

**Use this when**: Guide for creating effective skills. This skill should be used when users want to create a new skill (or update an existing skill) that extends Claude's capabilities with specialized knowledge, wor...

**Contents**:
- Skill Creator
  - About Skills
  - Core Principles
- PDF Processing
  - Quick start
  - Advanced features
- DOCX Processing
  - Creating documents
  - Editing documents
  - Skill Creation Process

### [web-artifacts-builder](skills/web-artifacts-builder/SKILL.md)

**Use this when**: Suite of tools for creating elaborate, multi-component claude.ai HTML artifacts using modern frontend web technologies (React, Tailwind CSS, shadcn/ui). Use for complex artifacts requiring state ma...

**Contents**:
- Web Artifacts Builder
  - Design & Style Guidelines
  - Quick Start
  - Reference

### [webapp-testing](skills/webapp-testing/SKILL.md)

**Use this when**: Toolkit for interacting with and testing local web applications using Playwright. Supports verifying frontend functionality, debugging UI behavior, capturing browser screenshots, and viewing browse...

**Contents**:
- Web Application Testing
  - Decision Tree: Choosing Your Approach
  - Example: Using with_server.py
  - Reconnaissance-Then-Action Pattern
  - Common Pitfall
  - Best Practices
  - Reference Files

---

## Enterprise & Communication Skills

### [doc-coauthoring](skills/doc-coauthoring/SKILL.md)

**Use this when**: Guide users through a structured workflow for co-authoring documentation. Use when user wants to write documentation, proposals, technical specs, decision docs, or similar structured content. This ...

**Contents**:
- Doc Co-Authoring Workflow
  - When to Offer This Workflow
  - Stage 1: Context Gathering
  - Stage 2: Refinement & Structure
  - Stage 3: Reader Testing
  - Final Review
  - Tips for Effective Guidance

### [internal-comms](skills/internal-comms/SKILL.md)

**Use this when**: A set of resources to help me write all kinds of internal communications, using the formats that my company likes to use. Claude should use this skill whenever asked to write some sort of internal ...

**Contents**:
  - When to use this skill
  - How to use this skill
  - Keywords

---

## Templates & Configuration

### [README](README.md)

**Use this when**: Documentation about Skills

**Contents**:
- Skills
- About This Repository
  - Disclaimer
- Skill Sets
- Try in Claude Code, Claude.ai, and the API
  - Claude Code
  - Claude.ai
  - Claude API
- Creating a Basic Skill
- My Skill Name
  - ... and 3 more sections

### [template-skill](template/SKILL.md)

**Use this when**: Replace with description of the skill and when Claude should use it.

**Contents**:
- Insert instructions below

---

## Other

### [architecture-diagrams](skills/architecture-diagrams/SKILL.md)

**Use this when**: Generate architecture diagrams from documentation maps, codebases, or system descriptions. Produces Mermaid, D2, or PlantUML diagrams. Use when user asks to visualize system architecture, create co...

**Contents**:
- Architecture Diagram Generator
  - Supported Output Formats
  - Diagram Types
  - Workflow
  - Helper Scripts
  - Best Practices
  - Example: Skills Repository Architecture
  - Keywords

### [3p-updates](skills/internal-comms/examples/3p-updates.md)

**Use this when**: Documentation about Instructions

**Contents**:
  - Instructions
  - Tools Available
  - Workflow
  - Formatting

### [company-newsletter](skills/internal-comms/examples/company-newsletter.md)

**Use this when**: Documentation about Instructions

**Contents**:
  - Instructions
  - Tools to use
  - Sections
  - Prioritization
  - Example Formats

### [faq-answers](skills/internal-comms/examples/faq-answers.md)

**Use this when**: Documentation about Instructions

**Contents**:
  - Instructions
  - Tools Available
  - Formatting
  - Guidance
  - Answer Guidelines

### [general-comms](skills/internal-comms/examples/general-comms.md)

**Use this when**: Documentation: general-comms

### [evaluation](skills/mcp-builder/reference/evaluation.md)

**Use this when**: Documentation about MCP Server Evaluation Guide

**Contents**:
- MCP Server Evaluation Guide
  - Overview
  - Quick Reference
  - Purpose of Evaluations
  - Evaluation Overview
  - Question Guidelines
  - Answer Guidelines
  - Evaluation Process
  - Output Format
  - Evaluation Examples
  - ... and 10 more sections

### [mcp_best_practices](skills/mcp-builder/reference/mcp_best_practices.md)

**Use this when**: Documentation about MCP Server Best Practices

**Contents**:
- MCP Server Best Practices
  - Quick Reference
  - Server Naming Conventions
  - Tool Naming and Design
  - Response Formats
  - Pagination
  - Transport Options
  - Security Best Practices
  - Tool Annotations
  - Error Handling
  - ... and 2 more sections

### [node_mcp_server](skills/mcp-builder/reference/node_mcp_server.md)

**Use this when**: Documentation about Node/TypeScript MCP Server Implementation Guide

**Contents**:
- Node/TypeScript MCP Server Implementation Guide
  - Overview
  - Quick Reference
  - MCP TypeScript SDK
  - Server Naming Convention
  - Project Structure
  - Tool Implementation
  - Zod Schemas for Input Validation
  - Response Format Options
  - Pagination Implementation
  - ... and 14 more sections

### [python_mcp_server](skills/mcp-builder/reference/python_mcp_server.md)

**Use this when**: Documentation about Python MCP Server Implementation Guide

**Contents**:
- Python MCP Server Implementation Guide
  - Overview
  - Quick Reference
  - MCP Python SDK and FastMCP
  - Server Naming Convention
  - Tool Implementation
- Initialize the MCP server
- Define Pydantic model for input validation
  - Pydantic v2 Key Features
  - Response Format Options
  - ... and 23 more sections

### [output-patterns](skills/skill-creator/references/output-patterns.md)

**Use this when**: Documentation about Output Patterns

**Contents**:
- Output Patterns
  - Template Pattern
  - Report structure
- [Analysis Title]
  - Executive summary
  - Key findings
  - Recommendations
  - Report structure
- [Analysis Title]
  - Executive summary
  - ... and 4 more sections

### [workflows](skills/skill-creator/references/workflows.md)

**Use this when**: Documentation about Workflow Patterns

**Contents**:
- Workflow Patterns
  - Sequential Workflows
  - Conditional Workflows

### [arctic-frost](skills/theme-factory/themes/arctic-frost.md)

**Use this when**: Documentation about Arctic Frost

**Contents**:
- Arctic Frost
  - Color Palette
  - Typography
  - Best Used For

### [botanical-garden](skills/theme-factory/themes/botanical-garden.md)

**Use this when**: Documentation about Botanical Garden

**Contents**:
- Botanical Garden
  - Color Palette
  - Typography
  - Best Used For

### [desert-rose](skills/theme-factory/themes/desert-rose.md)

**Use this when**: Documentation about Desert Rose

**Contents**:
- Desert Rose
  - Color Palette
  - Typography
  - Best Used For

### [forest-canopy](skills/theme-factory/themes/forest-canopy.md)

**Use this when**: Documentation about Forest Canopy

**Contents**:
- Forest Canopy
  - Color Palette
  - Typography
  - Best Used For

### [golden-hour](skills/theme-factory/themes/golden-hour.md)

**Use this when**: Documentation about Golden Hour

**Contents**:
- Golden Hour
  - Color Palette
  - Typography
  - Best Used For

### [midnight-galaxy](skills/theme-factory/themes/midnight-galaxy.md)

**Use this when**: Documentation about Midnight Galaxy

**Contents**:
- Midnight Galaxy
  - Color Palette
  - Typography
  - Best Used For

### [modern-minimalist](skills/theme-factory/themes/modern-minimalist.md)

**Use this when**: Documentation about Modern Minimalist

**Contents**:
- Modern Minimalist
  - Color Palette
  - Typography
  - Best Used For

### [ocean-depths](skills/theme-factory/themes/ocean-depths.md)

**Use this when**: Documentation about Ocean Depths

**Contents**:
- Ocean Depths
  - Color Palette
  - Typography
  - Best Used For

### [sunset-boulevard](skills/theme-factory/themes/sunset-boulevard.md)

**Use this when**: Documentation about Sunset Boulevard

**Contents**:
- Sunset Boulevard
  - Color Palette
  - Typography
  - Best Used For

### [tech-innovation](skills/theme-factory/themes/tech-innovation.md)

**Use this when**: Documentation about Tech Innovation

**Contents**:
- Tech Innovation
  - Color Palette
  - Typography
  - Best Used For

---

## Quick Reference: Skill Selection by User Intent

| User Says... | Load This Skill |
|--------------|-----------------|
| "Create a spreadsheet" / "Excel" / "formulas" | `xlsx` |
| "Word document" / "tracked changes" | `docx` |
| "PowerPoint" / "slides" / "presentation" | `pptx` |
| "PDF" / "extract text" / "fill form" | `pdf` |
| "Generative art" / "p5.js" / "flow field" | `algorithmic-art` |
| "Design" / "poster" / "visual art" | `canvas-design` |
| "Web UI" / "landing page" / "React component" | `frontend-design` |
| "Anthropic brand" / "brand colors" | `brand-guidelines` |
| "Theme" / "styling" / "apply colors" | `theme-factory` |
| "GIF for Slack" / "animated emoji" | `slack-gif-creator` |
| "MCP server" / "tool integration" | `mcp-builder` |
| "Create a skill" / "new skill" | `skill-creator` |
| "Complex artifact" / "shadcn" | `web-artifacts-builder` |
| "Test webapp" / "Playwright" / "screenshot" | `webapp-testing` |
| "Status update" / "newsletter" / "3P" | `internal-comms` |
| "Write a doc" / "proposal" / "spec" | `doc-coauthoring` |

---

*This map follows the Semantic Routing pattern: a lightweight index that enables targeted retrieval instead of context window flooding.*