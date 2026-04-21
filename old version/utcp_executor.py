# utcp_executor.py

from mcp_registry import get_tool

def execute_tool(call_json):
    """
    Executes tool in UTCP-style structured format

    Expected format:
    {
        "tool": "tool_name",
        "input": { ... }
    }
    """

    tool_name = call_json["tool"]
    tool_input = call_json["input"]

    # Fetch tool from registry
    tool = get_tool(tool_name)

    if not tool:
        raise Exception("Tool not found")

    # Validate required inputs (basic UTCP safety)
    for key in tool["schema"]["required"]:
        if key not in tool_input:
            raise Exception(f"Missing input: {key}")

    # Execute actual function
    result = tool["function"](**tool_input)

    return result