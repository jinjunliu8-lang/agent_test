from src.agent import Agent
from src.simple_agent import SimpleAgent


def demo_agent():
    agent = Agent("Python 学习助手")
    answer = agent.reply("函数和类有什么区别？")
    print("=== Agent 演示 ===")
    print(answer)
    print()


def demo_simple_agent():
    agent = SimpleAgent(
        prompt_file="prompts/system_prompt.txt",
        history_file="logs/chat_history.txt",
    )
    result = agent.reply("什么是文件读写？")
    print("=== SimpleAgent 演示 ===")
    print(result)
    print()


if __name__ == "__main__":
    demo_agent()
    demo_simple_agent()
