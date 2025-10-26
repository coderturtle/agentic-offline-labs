
# Reading Pack Generator (Multi-packs)

Packs available:
- `claude-code` (core)
- `claude-code-hooks` (Hooks Mastery)
- `mcp-servers` (MCP Servers Quickstart)
- `bedrock-enterprise` (Enterprise Playbook)

## Usage (from repo root)
```bash
pip install trafilatura markdownify

# Fetch a specific pack
make fetch-claude-code
make fetch-claude-code-hooks
make fetch-mcp-servers
make fetch-bedrock-enterprise

# Zip any pack to artifacts/
make zip-claude-code
make zip-mcp-servers
make zip-all

# List or clean outputs
make list-claude-code
make clean-claude-code
```
