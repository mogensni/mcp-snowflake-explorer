# The MCP has been added in the C:\Users\KU0\git-repos\stb-damp-sam\.storecode\claude-config\.claude.json

import re
import sys
from typing import Literal, TypedDict
from mcp.server.fastmcp import FastMCP
import snowflake.connector

user = 'mogens.nielsen@storebrand.no'
authenticator = 'externalbrowser'
account = 'cb20535.west-europe.azure'
warehouse = 'dev_transforming_sam_wh'
role = 'data_engineer_sam'

mcp = FastMCP("snowflake-explorer")


class TableColumn(TypedDict):
    name: str
    data_type: str
    nullable: str
    comment: str | None


class DescribeTableSuccess(TypedDict):
    ok: Literal[True]
    table_name: str
    column_count: int
    columns: list[TableColumn]


class DescribeTableError(TypedDict):
    ok: Literal[False]
    table_name: str
    error: str


type DescribeTableResult = DescribeTableSuccess | DescribeTableError

def is_safe_identifier(name: str) -> bool:
    """
    Ensures that the table name only contains safe characters:
    Letters, numbers, underscores, dots (for db.schema.table), and double quotes (for quoted identifiers).
    """
    # Only allow characters that are valid in Snowflake identifiers, and prevent SQL injection
    # Strictly block these characters: `;`, `--`, `*` and `'`
    pattern = r'^[a-zA-Z0-9_."]+$'
    return bool(re.match(pattern, name))

@mcp.tool()
def describe_snowflake_table(table_name: str) -> DescribeTableResult:
    """
    Queries Snowflake to get a description of the specified table, including its columns and their data types.
    Needs a fully qualified table name, including database and schema, e.g. "my_database.my_schema.my_table".
    """
    # Check input for code injection attempts
    if not is_safe_identifier(table_name):
        return {
            "ok": False,
            "table_name": table_name,
            "error": "Invalid table name. Only letters, numbers, underscores, dots, and double quotes are allowed.",
        }

    if ";" in table_name or "--" in table_name or "*" in table_name or "'" in table_name:
        return {
            "ok": False,
            "table_name": table_name,
            "error": "Invalid table name. The characters ;, --, *, and ' are not allowed.",
        }

    try:
        # Establish a connection to Snowflake
        ctx = snowflake.connector.connect(
            account=account,
            user=user,
            authenticator=authenticator,
            warehouse=warehouse,
            role=role
        )

        # Create a cursor object to execute SQL commands
        cs = ctx.cursor()
        try:
            # Execute the describe table command
            cs.execute(f"describe table {table_name}")
            results = cs.fetchall()

            columns: list[TableColumn] = [
                {
                    "name": row[0],
                    "data_type": row[1],
                    "nullable": row[3],
                    "comment": row[9],
                }
                for row in results
            ]
            return {
                "ok": True,
                "table_name": table_name,
                "column_count": len(columns),
                "columns": columns,
            }

        finally:
            cs.close()
            ctx.close()

    except Exception as e:
        return {
            "ok": False,
            "table_name": table_name,
            "error": f"Error describing table: {str(e)}",
        }

if __name__ == "__main__":
    # Check if you typed 'test' in the terminal
    if len(sys.argv) > 1 and sys.argv[1] == "test":
        print("--- RUNNING LOCAL TEST ---")
        # Replace this with a real table name from your Snowflake account
        test_table = "dwh_sam_base.conformed_dimension.dim_date"
        result = describe_snowflake_table(test_table)
        print(result)
    else:
        # Otherwise, run as a normal MCP server
        mcp.run()
