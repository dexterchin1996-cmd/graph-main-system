---
name: graph-main-system
description: Graph as main function for AI coding config. Use when user says graph main system, config as graph, organize config/skills/agents, distinguish graph types, build/query/edit/verify graph, first-scan new project, enforce verification gates. Covers config, knowledge, task, dependency, agent, state, layered, evidence graphs. Do not use for single-file small edit or pure text QA with no relationships.
---
# Graph Main System
Graph is config, config is graph. Single graph.json is only source. File tree generated from graph. Per-project wins over defaults. Break default -> add override_reason, verifier warns not block.
8 types: Config=startup/permissions, Knowledge=ownership/dependency/memory, Task=order/blocking, Dependency=blast radius, Agent=next branches, State=lifecycle, Layered=anti-skip, Evidence=proof. No relationship -> no graph, use text search.
Layers: L0 Main / L1 Endpoint / L2 Feature / L3 Task / L4 Execution / L5 Memory-Config. Limits are suggestions.
Entry: No entry, no graph. name unique+required. type/layer/parent/verifier/memory_refs per-project: fill if has, empty if not, never force. custom_fields allowed. id stable, never reused.
Gates: Trigger->check->gate->callback. Gate runs check. Agent must not write/edit check. Fix code not tests. Most end-to-end check is gate. Self-report invalid. SKIP=fail. Missing precondition=fail.
First-scan: read-only scan -> sandbox rehearsal -> dry-run preview -> backup+restore-verified -> small batch -> full run. Permission is not sandbox.
Workflow: read graph verify PASS -> competency questions -> pick type -> first-scan if new -> enter via node-entry -> task graph for order + dependency for blast radius -> gate passes -> status only by evidence + backup chain + update graph + verify hash.

## Memory + Search
This skill strengthens memory and search. Memory: L5 Memory-Config holds memory/config/skill, only referenced, never edited in place. New task must check L5 first. Duplicate does not create new node, only bump ref_count. memory_refs links task-memory-evidence, traceable. Status changes only by evidence + backup chain. Self-report invalid. Search: do not full-text scan first. Walk graph from entry node via belongs_to / references_memory / uses_skill / depends_on_config. Task graph gives order, dependency graph gives blast radius, evidence graph gives proof. No relationship -> text search. With relationship -> graph search, from keywords to relationships.
