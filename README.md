# agent_test

一个 Python Agent 原型项目，演示两种 Agent 实现方式。

## 项目结构

```
├── main.py                # 统一入口
├── src/
│   ├── agent.py           # 基础 Agent 类
│   └── simple_agent.py    # 带提示词加载和历史记录的 Agent 类
├── config/
│   ├── agent_config.json  # Agent 配置
│   └── model_config.json  # 模型参数配置
├── prompts/
│   └── system_prompt.txt  # 系统提示词
├── data/
│   └── questions.txt      # 练习题列表
├── notes/
│   └── study_notes.txt    # 学习笔记
└── logs/
    └── chat_history.txt   # 聊天历史记录
```

## 运行

```bash
python main.py
```
