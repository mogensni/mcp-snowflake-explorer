# Read me

## What is this?

An MCP server that can run a `desc table [table_name]` on Snowflake, that is all it can do.
Authentication is via browser, so you need to have access to Snowflake.

## How to use this?

Ask your agent to describe [fully qualified tablename]
E.g.
> Describe table `[database].[schema].[table]`

The MCP can be tested with the command `uv run server.py test`. That commands describes `dwh_sam_base.conformed_dimension.dim_date`.

## Setup this

To add the MCP server to a workspace, cd to that workspace and run `storecode mcp add snowflake-explorer --scope user -- uv --directory [path to MCP] run server.py`
Then the MCP will be added to `[workspace]]\.storecode\claude-config\.claude.json`

Example of `.claude.json` MCP config

```json
  "mcpServers": {
    "snowflake-explorer": {
      "type": "stdio",
      "command": "uv",
      "args": [
        "--directory",
        "[path to MCP]",
        "run",
        "server.py"
      ],
      "env": {}
    }
  }
```
