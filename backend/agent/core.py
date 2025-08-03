import openai

class DevOpsAgent:
    def __init__(self, memory=None):
        self.memory = memory or []

    def think(self, prompt):
        self.memory.append(prompt)
        completion = openai.ChatCompletion.create(
            model="gpt-4",
            messages=[{"role": "user", "content": prompt}]
        )
        result = completion.choices[0].message["content"]
        self.memory.append(result)
        return result
