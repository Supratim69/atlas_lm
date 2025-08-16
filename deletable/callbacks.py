from langchain.callbacks.base import BaseCallbackHandler


class StepLogger(BaseCallbackHandler):
    def __init__(self):
        self.steps = []

    def on_tool_start(self, serialized, input_str, **kwargs):
        tool_name = serialized.get("name", "Unknown Tool")
        self.steps.append({"tool": tool_name, "input": input_str, "output": None})

    def on_tool_end(self, output, **kwargs):
        if self.steps:
            self.steps[-1]["output"] = output

    def get_summary(self):
        summary_lines = []
        for i, step in enumerate(self.steps, start=1):
            summary_lines.append(
                f"Step {i}: {step['tool']} → Input: {step['input']} → Output: {step['output']}"
            )
        return "\n".join(summary_lines)
