import os, json
from openai import OpenAI
import os

client = OpenAI(api_key=os.environ["OPENAI_API_KEY"])

def run_agent(goal, tools, max_steps=10):
    messages = [{"role": "user", "content": goal}]
    for _ in range(max_steps):
        resp = llm.chat(messages, tools=tools.schemas)
        messages.append(resp.message)
        if not resp.tool_calls:
            return resp.content                      # final answer
        for call in resp.tool_calls:
            result = tools.run(call.name, call.args)  # execute
            messages.append({"role": "tool", "tool_call_id": call.id,
                             "content": str(result)})
    raise RuntimeError("max steps exceeded")
