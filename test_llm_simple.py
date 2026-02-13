"""
简单测试 LLM 调用
"""

import config
import analyst_agents

print("=" * 60)
print("LLM 配置检查")
print("=" * 60)

print(f"LLM_API_KEY: {'***' if config.LLM_API_KEY and config.LLM_API_KEY != 'your_llm_api_key_here' else '未配置'}")
print(f"LLM_BASE_URL: {config.LLM_BASE_URL}")
print(f"LLM_MODEL: {config.LLM_MODEL}")
print(f"REQUEST_TIMEOUT: {config.REQUEST_TIMEOUT}")

if config.LLM_API_KEY == "your_llm_api_key_here" or not config.LLM_API_KEY:
    print("\n[ERROR] LLM_API_KEY 未配置!")
    print("请在前端配置页面输入您的 LLM API Key")
else:
    print("\n[OK] LLM 配置已设置")
    print("\n尝试调用 LLM...")

    analyst = analyst_agents.MacroAnalyst()

    # 测试 prompt
    test_data = "当前饰品大盘指数：2177.03，日涨跌幅+1.62%，市场情绪等级：活跃，今日在线人数：120万，峰值：155万。"

    print(f"\n测试数据: {test_data}")

    result = analyst.analyze(test_data)

    print(f"\nLLM 返回结果:\n{result}")
