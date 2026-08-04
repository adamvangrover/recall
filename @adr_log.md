---
type: decision_ledger
project: Total Recall System
---

# Architecture Decision Records (ADR)

This file maintains the contextual history of critical architectural choices to prevent context collapse and regressions.

## ADR-001: Modular Neuro-Symbolic Memory File System

**Date:** 2024-05-18

**Context:**
Autonomous "adversarial" coding agents often suffer from context collapse over long timelines when a single monolithic context file is used (e.g., `AGENTS.md` or `.cursorrules`). The LLM forgets why a piece of code was written and may attempt to change it, re-introducing bugs, and generating noise when processing the context.

**Decision:**
We adopted a modular neuro-symbolic memory layer where memory is broken down into a strictly enforced, semantic hierarchy:
1. `@system_architecture.md`: The symbolic foundation and immutable laws.
2. `@current_context.md`: The active state or short-term working memory.
3. `docs/memory/`: The knowledge graph of semantic nodes.
4. `@adr_log.md`: The decision ledger or contextual history.
These markdown files will act as an API that the LLM agent can query and mutate (read/write loop) to persistently document the architecture.

**Consequences:**
- The LLM agent requires explicit instructions or tooling to systematically update these state files when resolving bugs, changing architecture, or completing objectives.
- Old context mechanisms (like large monolithic `AGENTS.md` files) might need to be deprecated or refactored into this new structure.
- Reduces hallucination rates and allows massive modular scale.

## ADR-002: Modular Expansion of Memory Primitives

**Date:** 2024-05-18

**Context:**
To achieve the long-term goal of the Recall system, the architecture must support robust compatibility with multiple data layers, seamless transition between raw binary states and natural language, and rigorous token state management.

**Decision:**
Expanded the memory layer by introducing specific ontologies, data layer abstractions, modular connectors, and state management rules. The file structure within `docs/memory/` now acts as an extensible graph encompassing:
- Ontologies (Core Entities and semantics)
- Data Layers (Storage abstraction and NL translation)
- Connectors (Specific DB implementations like ChromaDB)
- State Management (Token lifecycle and representation switching)

**Consequences:**
- Further compartmentalizes architectural rules, requiring agents to traverse subdirectories for specific contexts.
- Enables more precise injection of rules related to data storage format and token budgeting.

## ADR-003: Autonomous Memory Consolidation and Read/Write Protocol

**Date:** 2024-07-18

**Context:**
The modular neuro-symbolic memory structure (introduced in ADR-001) effectively segments context. However, relying purely on static markdown files assumes either human intervention or implicit behavior from the agent to keep states updated, leading to potential drift between code reality and architectural documentation.

**Decision:**
Implemented a formal Read/Write Protocol with explicit MCP tooling (`update_memory_file`). This tool allows the LLM to programmatically edit the core memory files (`@current_context.md`, `@adr_log.md`, `@system_architecture.md`, and `docs/memory/*`). We established the "Memory Consolidation (Write Loop)" as a core invariant, explicitly instructing the LLM to update its state and context files after significant changes or completed tasks.

**Consequences:**
- The LLM can now actively maintain its own context, updating the "active state" and logging decisions autonomously.
- Tool exposure requires safety bounds to restrict file access purely to designated memory markdown files, preventing inadvertent modification of source code via the memory consolidation tool.

## ADR-003: Interactive UI and Strict Diátaxis Documentation

**Date:** 2024-05-18

**Context:**
The core system functionality works well, but the CLI lacks semantic highlighting, making human review of complex signals difficult. Additionally, while the `.ans` files work, they lacked a strict schema, and documentation was sparse, meaning agents could drift from the core memory architecture without clear reference material.

**Decision:**
1.  Upgraded the CLI (`src/ui/cli.py`) to utilize the `rich` library to render tables, markdown, and panels, ensuring key intelligence signals are easily parsable.
2.  Standardized the `.ans` files across the codebase to prepend a strict YAML frontmatter, acting as semantic filters to complement the `<system_graph>` XML.
3.  Expanded the Diátaxis documentation (`docs/`) to act as the central reference point, explicitly detailing the new UI and providing guides on how agents must interact with the `.ans` schema.

**Consequences:**
-   The `rich` library is now a required dependency for UI rendering.
-   Agents modifying the system must strictly adhere to the `docs/reference/ans_schema.md` when updating or creating new `.ans` files.
