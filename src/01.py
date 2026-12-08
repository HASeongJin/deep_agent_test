from deepagents import create_deep_agent

# 시스템 프롬프트
basic_agent = create_deep_agent(
    model="claude-sonnet-5-5",
    system_prompt="당신은 도움이 되는 AI 비서입니다."
)
agent = basic_agent

response = agent.invoke({"messages": [{"role": "user", "content": "안녕하세요!"}]})
print(response["messages"][-1].content)
