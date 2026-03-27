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

Clone the repo to somewhere on your computer. It uses `uv`, so you may have to install that https://docs.astral.sh/uv/getting-started/installation/.

Add the MCP server to a workspace by cd-ing to that workspace and run `storecode mcp add snowflake-explorer --scope user -- uv --directory [path to MCP] run server.py`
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
