# LLM客户端
from llm_client import HelloAgentsLLM

class ReflectionClient:
    def __init__(self):
        self.llm = HelloAgentsLLM()

    def generate(self, prompt):
        messages = [{"role": "user", "content": prompt}]
        return self.llm.think(messages=messages)
