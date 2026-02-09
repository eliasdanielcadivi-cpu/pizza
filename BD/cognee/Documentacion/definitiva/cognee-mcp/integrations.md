> ## Documentation Index
> Fetch the complete documentation index at: https://docs.cognee.ai/llms.txt
> Use this file to discover all available pages before exploring further.

# Client Integrations

> Connect Cognee MCP to your AI development tools

Cognee MCP works with AI development tools that support the Model Context Protocol. These clients connect to your Cognee MCP server and provide access to memory management, code intelligence, and data operations through their interfaces.

The client configuration is the same whether your MCP server runs in standalone mode or connects to a centralized Cognee backend. The server architecture is transparent to clients.

## Available Clients

<CardGroup cols={2}>
  <Card title="Cursor" href="/cognee-mcp/integrations/cursor" icon="code">
    AI-powered code editor with native MCP support
  </Card>

  <Card title="Claude Code" href="/cognee-mcp/integrations/claude-code" icon="bot">
    Command-line AI assistant from Anthropic
  </Card>

  <Card title="Cline" href="/cognee-mcp/integrations/cline" icon="terminal">
    VS Code extension for AI-assisted development
  </Card>

  <Card title="Continue" href="/cognee-mcp/integrations/continue" icon="play">
    Open-source AI coding assistant for VS Code and JetBrains
  </Card>

  <Card title="Roo Code" href="/cognee-mcp/integrations/roo-code" icon="zap">
    VS Code extension for AI-powered development
  </Card>
</CardGroup>

## Configuration Options

Each integration requires a configuration file that tells the client how to connect to your Cognee MCP server. You have two options:

### Docker (HTTP Transport)

Use this if you started Cognee MCP with Docker using the quickstart guide. The client connects to the server over HTTP.

```json  theme={null}
{
  "mcpServers": {
    "cognee": {
      "url": "http://localhost:8000/mcp"
    }
  }
}
```

### Local (stdio Transport)

Use this if you cloned the Cognee repository and run the server from source. The client starts the server as a subprocess and communicates through standard input/output.

```json  theme={null}
{
  "mcpServers": {
    "cognee": {
      "command": "uv",
      "args": [
        "--directory",
        "/absolute/path/to/cognee-mcp",
        "run",
        "cognee-mcp"
      ],
      "env": {
        "LLM_API_KEY": "your-api-key"
      }
    }
  }
}
```

The configuration file location and exact format varies by client. See the specific integration guide for your tool.

## Next Steps

Choose your client from the cards above to see detailed setup instructions for that specific tool.
