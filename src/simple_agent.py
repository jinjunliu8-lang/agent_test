from pathlib import Path


class SimpleAgent:
    def __init__(self, prompt_file, history_file):
        self.prompt_file = Path(prompt_file)
        self.history_file = Path(history_file)

    def load_prompt(self):
        with open(self.prompt_file, "r", encoding="utf-8") as f:
            return f.read()

    def save_history(self, user_message, answer):
        self.history_file.parent.mkdir(exist_ok=True)
        with open(self.history_file, "a", encoding="utf-8") as f:
            f.write(f"用户:{user_message}\n")
            f.write(f"Agent:{answer}\n")
            f.write("---\n")

    def reply(self, user_message):
        system_prompt = self.load_prompt()
        answer = f"{system_prompt}\n我收到你的问题：{user_message}"
        self.save_history(user_message, answer)
        return answer
