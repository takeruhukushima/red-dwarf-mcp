# Red Dwarf MCP Server

This is an MCP server that integrates the `polis-community/red-dwarf` library to provide deliberation analysis for Polis conversations.

## Features

- **Agora Pipeline Analysis**: Uses the statistically rigorous Agora pipeline for statement selection and consensus scoring.
- **Polis Data Loading**: Load data directly from a Polis conversation ID or from local JSON files.
- **Representative Statements**: Identifies key statements that define each participant group.
- **Consensus Statements**: Identifies statements that have broad agreement or disagreement across all groups.

## Tools

### `analyze_polis_conversation`
Analyzes a Polis conversation using its ID.
- `polis_id`: The Polis conversation ID (e.g., "r2dfw8eambusb8buvecjt").

### `analyze_polis_files`
Analyzes Polis data from local JSON files.
- `votes_path`: Path to `votes.json`.
- `comments_path`: Path to `comments.json`.

## Usage

### Running the server
```bash
uv run server.py
```

### Configuration for Claude Desktop
Add the following to your `claude_desktop_config.json`:

```json
{
  "mcpServers": {
    "red-dwarf": {
      "command": "uv",
      "args": [
        "--directory",
        "/your/paths/red-dwarf-mcp",
        "run",
        "server.py"
      ]
    }
  }
}
```
