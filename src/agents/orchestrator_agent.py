from tools.tool_registry import TOOLS


class OrchestratorAgent:
    def call_tool(self, tool_name, input_data):
        if tool_name not in TOOLS:
            raise ValueError(f'Tool {tool_name} not found')
        return TOOLS[tool_name](input_data)
