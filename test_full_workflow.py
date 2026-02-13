"""
测试完整工作流
"""

import full_workflow


def test_with_mock_data():
    """使用模拟数据测试"""
    print("=" * 60)
    print("测试完整工作流（模拟模式）")
    print("=" * 60)

    # 创建工作流
    workflow = full_workflow.FullAnalysisWorkflow()

    # 使用 test_result.txt 中的数据模拟测试
    mock_formatted_data = {
        "macro": "当前饰品大盘指数：0，日涨跌幅+2.74%，市场情绪等级：中等 (平稳)，今日在线人数：0万，峰值：0万。",
        "wear": "饰品名称：★ M9 Bayonet | 巨龙传说 (略有磨损)，涨跌幅：1日+0.5%, 7日+2.3%, 30日-12.0%，**[价格下行]**：30日跌幅超过10%，存在价格下行风险，近期成交量：15件，BUFF平台：在售89件，求购12件，供需比7.4:1，卖压较重，流动性评分中等。",
        "category": "该饰品属于【匕首】板块，板块7日整体上涨+0.07%，资金呈现净流入状态，该品类总市值：257248.19万元。",
        "supply_demand": "180天内存世量从1500件变至1800件(+20.0%)，**[风险警告]**：库存增长率超过15%，存在严重通胀风险。",
        "lease": "短租年化收益率2.48%，长租年化收益率6.00%，(高收益)，过去90天在租数量呈上升趋势，租赁需求旺盛，建议过户价：¥1250。"
    }

    # 调用分析师团队
    print("\n调用 AI 专家团队...")
    reports = workflow.analyst_team.analyze_item(mock_formatted_data)

    # 生成完整报告
    print("\n生成完整报告...")
    full_markdown = workflow.analyst_team.get_full_markdown_report(reports)

    # 解析评分
    score, verdict = workflow._parse_final_report(reports["head"])

    print("\n" + "=" * 60)
    print("分析结果摘要")
    print("=" * 60)
    print(f"综合评分：{score}/100")
    print(f"投资建议：{verdict}")
    print("\n完整报告内容：")
    print("=" * 60)
    print(full_markdown)


def test_with_real_api():
    """使用真实 API 测试"""
    print("=" * 60)
    print("测试完整工作流（真实 API）")
    print("=" * 60)

    # 创建工作流
    workflow = full_workflow.get_full_workflow()

    # 测试一个真实的饰品 ID（M9 巨龙略有磨损）
    template_id = 730890  # M9 巨龙 FT

    print(f"\n分析饰品 ID：{template_id}")

    # 执行完整分析
    result = workflow.analyze_by_template_id(template_id)

    print("\n" + "=" * 60)
    print("分析结果摘要")
    print("=" * 60)
    print(f"饰品名称：{result['item_name']}")
    print(f"综合评分：{result['score']}/100")
    print(f"投资建议：{result['verdict']}")

    # 导出报告
    print("\n导出报告...")
    workflow.export_report_to_file(result)
    workflow.export_result_to_json(result)


if __name__ == "__main__":
    import sys

    if len(sys.argv) > 1 and sys.argv[1] == "--real":
        # 使用真实 API 测试
        test_with_real_api()
    else:
        # 使用模拟数据测试
        test_with_mock_data()
