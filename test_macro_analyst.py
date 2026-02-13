"""
测试宏观数据获取和分析
"""

import config
import csqaq_client
import data_formatter
import analyst_agents
import prompts

def test_macro_data_fetch():
    """测试宏观数据获取"""
    print("=" * 60)
    print("测试 1: 获取宏观数据")
    print("=" * 60)

    client = csqaq_client.get_client()
    macro_data = client.fetch_current_data()

    if macro_data and "data" in macro_data:
        print("[OK] 宏观数据获取成功")
        print(f"数据内容: {macro_data}")
    else:
        print("[FAIL] 宏观数据获取失败")
        print(f"返回: {macro_data}")

    return macro_data

def test_macro_data_format(macro_data):
    """测试宏观数据格式化"""
    print("\n" + "=" * 60)
    print("测试 2: 格式化宏观数据")
    print("=" * 60)

    formatted = data_formatter.DataFormatter.format_macro_data(macro_data)
    print(f"格式化结果:\n{formatted}")

    return formatted

def test_macro_prompt_generation(formatted_data):
    """测试宏观分析师 prompt 生成"""
    print("\n" + "=" * 60)
    print("测试 3: 生成宏观分析师 prompt")
    print("=" * 60)

    prompt = prompts.get_macro_prompt(formatted_data)
    print(f"Prompt:\n{prompt}")

    return prompt

def test_llm_call(prompt):
    """测试 LLM 调用"""
    print("\n" + "=" * 60)
    print("测试 4: 调用 LLM API")
    print("=" * 60)

    print(f"LLM 配置:")
    print(f"  - API Key: {'***' if config.LLM_API_KEY and config.LLM_API_KEY != 'your_llm_api_key_here' else '未配置'}")
    print(f"  - Base URL: {config.LLM_BASE_URL}")
    print(f"  - Model: {config.LLM_MODEL}")

    if config.LLM_API_KEY == "your_llm_api_key_here" or not config.LLM_API_KEY:
        print("\n[FAIL] LLM_API_KEY 未配置，请先配置 API Key")
        return None

    analyst = analyst_agents.MacroAnalyst()
    result = analyst.call_llm(prompt)

    print(f"\nLLM 返回结果:\n{result}")
    return result

def test_macro_analyst_direct():
    """直接测试宏观分析师"""
    print("\n" + "=" * 60)
    print("测试 5: 直接调用宏观分析师")
    print("=" * 60)

    # 获取宏观数据
    client = csqaq_client.get_client()
    macro_data = client.fetch_current_data()

    if not macro_data or "data" not in macro_data:
        print("[FAIL] 宏观数据获取失败，使用模拟数据")

        # 使用模拟数据进行测试
        mock_macro_data = {
            "data": {
                "sub_index_data": [{"id": 1, "index_value": 2013.81, "chg_rate": -0.47}],
                "greedy_status": {"level": "high", "label": "活跃"},
                "online_number": {"current": 120, "peak": 155}
            }
        }
        formatted = data_formatter.DataFormatter.format_macro_data(mock_macro_data)
    else:
        formatted = data_formatter.DataFormatter.format_macro_data(macro_data)

    print(f"格式化数据: {formatted}")

    analyst = analyst_agents.MacroAnalyst()
    result = analyst.analyze(formatted)

    print(f"\n宏观分析师报告:\n{result}")
    return result

if __name__ == "__main__":
    print("\n" + "=" * 60)
    print("宏观市场分析师调试工具")
    print("=" * 60)

    # 逐步测试
    macro_data = test_macro_data_fetch()
    formatted = test_macro_data_format(macro_data)
    prompt = test_macro_prompt_generation(formatted)
    llm_result = test_llm_call(prompt)

    # 或者直接测试宏观分析师
    print("\n" + "=" * 60)
    print("直接测试宏观分析师")
    print("=" * 60)
    final_result = test_macro_analyst_direct()

    print("\n" + "=" * 60)
    print("测试完成")
    print("=" * 60)
