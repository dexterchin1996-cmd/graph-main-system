# graph-main-system - open-source skill tool
Graph as main function for AI coding config. Config is graph, graph is config. One graph.json = only source. File tree from graph.
This repo is ONLY generic tool. NO real project graph, NO real project names/paths/business logic. Your project graph stays local. Never commit it.
Quick start: 1. Copy folder to ~/.config/opencode/skills/graph-main-system/ 2. Replace EXAMPLE nodes with your project, locally. 3. Verify: python3 scripts/verify-graph.py --graph ./graph # RESULT: PASS 4. Paste to agent: Use graph-main-system. First read graph/graph.json + node-entry.json + edge-rules.json + layers.json, run scripts/verify-graph.py, only act when RESULT is PASS. Graph is config, config is graph. Per-project wins over defaults: break default -> override_reason, warn not block.
Layers L0 Main, L1 Endpoint, L2 Feature, L3 Task, L4 Execution, L5 Memory-Config. Limits are suggestions.
Do NOT publish your project graph. This repo is tool, your graph is data.
