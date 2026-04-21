# mcp_registry.py

# Dictionary to store all tools
TOOLS = {}

def register_tool(name, func, schema):
    """
    Registers a tool in MCP-style registry

    name   -> tool name (string)
    func   -> actual function
    schema -> required inputs
    """
    TOOLS[name] = {
        "function": func,
        "schema": schema
    }

def get_tool(name):
    """
    Fetch tool by name
    """
    return TOOLS.get(name)