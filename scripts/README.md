# Scripts

Helper scripts for the Buildly MCP Server.

## `test_mcp_docker.sh`

Smoke-tests the MCP stdio server running inside the `buildly-agent-manager`
Docker container by piping a JSON-RPC `tools/list` request to it.

```bash
docker compose up --build -d buildly-agent
bash scripts/test_mcp_docker.sh
```

Expected output: a JSON-RPC response listing the server's tools.
