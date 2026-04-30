class Agent:
    def __init__(self,name):
        self.name = name

    def build_prompt(self,user_question):
        return f"你是{self.name},请回答:{user_question}"


    def reply(self,user_question):
        prompt = self.build_prompt(user_question)
        return f"我会把这个 prompt 发给大模型:\n{prompt}"



agent = Agent("Python 学习助手")

answer = agent.reply("函数和类有什么区别？")

print(answer)

