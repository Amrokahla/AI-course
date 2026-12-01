# The agent loop written by hand: ask the model, run the tool it names, feed the result back, repeat.

from google.genai import types

from assistant.agent.declarations import TOOLS
from assistant.core.settings import settings

NO_AFC = types.AutomaticFunctionCallingConfig(disable=True)


class Agent:
    def __init__(self, gemini, tools):
        self.gemini = gemini
        self.dispatch = tools.dispatch()
        self.trace = []

    def config(self, mode=None):
        tool_config = None
        if mode:
            tool_config = types.ToolConfig(
                function_calling_config=types.FunctionCallingConfig(mode=mode))
        return types.GenerateContentConfig(
            tools=[TOOLS],
            tool_config=tool_config,
            automatic_function_calling=NO_AFC,
            thinking_config=types.ThinkingConfig(thinking_budget=0))

    def ask(self, contents, mode=None):
        return self.gemini.client.models.generate_content(
            model=settings.chat_model, contents=contents, config=self.config(mode))

    def run(self, goal, max_steps=6):
        history = [types.Content(role="user", parts=[types.Part(text=goal)])]
        self.trace = []

        for step in range(1, max_steps + 1):
            reply = self.ask(history)
            part = reply.candidates[0].content.parts[0]
            history.append(reply.candidates[0].content)

            if not part.function_call:
                self.trace.append({"step": step, "kind": "answer", "text": part.text.strip()})
                return part.text.strip()

            call = part.function_call
            result = self.dispatch[call.name](**dict(call.args))
            self.trace.append({"step": step, "kind": "call", "tool": call.name,
                               "args": dict(call.args), "result": result})
            history.append(types.Content(role="user", parts=[
                types.Part(function_response=types.FunctionResponse(name=call.name, response=result))]))

        return f"gave up after {max_steps} steps"
