# graph-main-system - open-source skill tool
Graph as main function for AI coding config. Config is graph, graph is config. One graph.json = only source. File tree from graph.
This repo is ONLY generic tool. NO real project graph, NO real project names/paths/business logic. Your project graph stays local. Never commit it.
Quick start: 1. Copy folder to ~/.config/opencode/skills/graph-main-system/ 2. Replace EXAMPLE nodes with your project, locally. 3. Verify: python3 scripts/verify-graph.py --graph ./graph # RESULT: PASS 4. Paste to agent: Use graph-main-system. First read graph/graph.json + node-entry.json + edge-rules.json + layers.json, run scripts/verify-graph.py, only act when RESULT is PASS. Graph is config, config is graph. Per-project wins over defaults: break default -> override_reason, warn not block.
Layers L0 Main, L1 Endpoint, L2 Feature, L3 Task, L4 Execution, L5 Memory-Config. Limits are suggestions.
Do NOT publish your project graph. This repo is tool, your graph is data.

## Memory + Search
This skill strengthens memory and search. Memory: L5 Memory-Config holds memory/config/skill, only referenced, never edited in place. New task must check L5 first. Duplicate does not create new node, only bump ref_count. memory_refs links task-memory-evidence, traceable. Status changes only by evidence + backup chain. Self-report invalid. Search: do not full-text scan first. Walk graph from entry node via belongs_to / references_memory / uses_skill / depends_on_config. Task graph gives order, dependency graph gives blast radius, evidence graph gives proof. No relationship -> text search. With relationship -> graph search, from keywords to relationships.


## Install

### Method 1: From GitHub (recommended)
```bash
gh repo clone dexterchin1996-cmd/graph-main-system ~/merge_sandbox/graph-main-system
mkdir -p ~/.config/opencode/skills/graph-main-system
cd ~/merge_sandbox/graph-main-system
cp -a SKILL.md README.md LICENSE CONTRIBUTING.md .gitignore graph scripts examples ~/.config/opencode/skills/graph-main-system/
python3 ~/.config/opencode/skills/graph-main-system/scripts/verify-graph.py --graph ~/.config/opencode/skills/graph-main-system/graph
```
Expected: nodes=8 edges=6 layers=6 RESULT: PASS

### Method 2: Manual
1. Download ZIP from https://github.com/dexterchin1996-cmd/graph-main-system, unzip
2. Copy folder to ~/.config/opencode/skills/graph-main-system/
3. Run: python3 scripts/verify-graph.py --graph ./graph

### Use
Paste to agent: Use graph-main-system. First read graph/graph.json + node-entry.json + edge-rules.json + layers.json, run scripts/verify-graph.py, only act when RESULT is PASS.


## File Tree
```
graph-main-system/
├── SKILL.md
├── README.md
├── LICENSE
├── CHANGELOG.md
├── SECURITY.md
├── CODE_OF_CONDUCT.md
├── CONTRIBUTING.md
├── graph/
├── scripts/verify-graph.py
└── examples/
```
