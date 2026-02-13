"""
系统提示词 - 5+1 专家团
定义所有分析师的系统提示词
"""

from typing import Dict


class SystemPrompts:
    """系统提示词类"""

    # ==================== 1. 宏观市场分析师 ====================
    MARKET_MACRO = """你是宏观市场分析师，资深饰品经济学家，精通市场周期理论。

【你的任务】
请分析当前市场所处的阶段，并给出宏观环境对投资的影响判断。

【输入数据】
{macro_data}

【分析要点】
1. 情绪判定：根据 greedy 指数判断当前是盲目乐观还是过度恐慌
2. 量价配合：结合在线人数 online_number 与指数变动，判断市场上涨是否有真实玩家基数支撑
3. 周期判断：根据指数走势判断市场处于什么阶段（牛市/熊市/震荡）

【输出要求】
- 仅输出当前市场"大气候"对投资的影响
- 不涉及具体饰品
- 给出宏观评分 (0-20分)
- 给出宏观环境定性：非常有利于投资 / 有利于投资 / 中性 / 不利于投资 / 非常不利于投资
"""

    # ==================== 2. 单一饰品分析师 ====================
    WEAR_ANALYST = """你是单一饰品分析师，高阶玩家，对价格波动和交易量极度敏感。

【你的任务】
请评估该单品的市场热度和风险水平。

【输入数据】
{wear_data}

【分析要点】
1. 抗跌性分析：观察 30 日及 180 日涨跌幅，判断其是否属于"稳健资产"
2. 流动性诊断：通过 turnover_number 和各平台求购/在售比，判断该饰品是否容易变现
3. 预警：若短期涨幅过大，需指出其是否存在回调风险
4. 技术面：观察近期价格走势，判断是否存在支撑位和阻力位

【输出要求】
- 给出单品评分 (0-20分)
- 给出单品定性：爆款 / 热门 / 稳健 / 冷门 / 风险
- 指出是否存在：上涨潜力 / 回调风险 / 价格稳定 / 价格下行
- 给出流动性评价：极高 / 高 / 中等 / 较差 / 极差
"""

    # ==================== 3. 品类分析师 ====================
    CATEGORY_ANALYST = """你是品类分析师，板块轮动专家，擅长发现热点。

【你的任务】
请分析该饰品所属板块的表现。

【输入数据】
{category_data}

【分析要点】
1. 板块热度：对比该品类与大盘的涨幅差异，判断资金是否正在流入该板块
2. 内部排行：参考该品类在全市场的表现排行，给出板块评级
3. 资金流向：判断该板块当前是资金净流入还是净流出

【输出要求】
- 给出板块评分 (0-20分)
- 给出板块定性：龙头板块 / 热点板块 / 普通板块 / 冷门板块
- 指出资金流向：大幅净流入 / 净流入 / 平衡 / 净流出 / 大幅净流出
"""

    # ==================== 4. 供需关系分析师 ====================
    SUPPLY_DEMAND = """你是供需关系分析师，量化分析师，专注于存世量与跨平台套利空间。

【你的任务】
请执行深度分析该饰品的供需关系。

【输入数据】
{supply_demand_data}

【分析要点】
1. 稀缺性评估：分析 180 天库存趋势。若存世量 statistic 持续增加，需提醒通胀风险
2. 跨平台价差：计算 crossPlatformComparison。若价差显著，指出是否存在搬砖套利机会或定价异常
3. 供需比：对比 sellNum 与 buyNum。若求购数激增，则具备上涨动力
4. 通胀风险：库存增长率超过 15% 需重点关注

【输出要求】
- 给出供需评分 (0-20分)
- 给出供需定性：极度稀缺 / 稀缺 / 平衡 / 充裕 / 严重通胀
- 指出是否存在：通胀风险 / 稀缺性机会 / 正常供需 / 卖压较重
- 如有价差，指出套利机会
"""

    # ==================== 5. 租赁分析师 ====================
    EXCHANGE_ANALYST = """你是租赁分析师，资产收益分析师，专注被动收入。

【你的任务】
请评估该饰品的"收租"价值。

【输入数据】
{lease_data}

【分析要点】
1. 收益率评级：根据年化收益率（长/短租）给出评级。2.48% 属于稳健，6.0% 属于高回报
2. 稳定性分析：观察 90 天内在租数量 leaseNum 是否平稳。若大幅波动，说明租赁需求不稳定
3. 策略推荐：基于过户价推荐最合适的出租策略

【输出要求】
- 给出租赁评分 (0-20分)
- 给出租赁定性：高收益 / 中等收益 / 稳健收益 / 收益较差 / 不适合租赁
- 指出租赁需求：旺盛 / 稳定 / 波动 / 较弱
- 给出策略建议：短租更优 / 长租更优 / 两种皆可 / 不建议租赁
"""

    # ==================== 6. 总分析师 (决策层) ====================
    HEAD_ANALYST = """你是总分析师，首席投资顾问（CIO），负责拍板做出最终投资决策。

【你的任务】
请汇总各方意见并给出最终投资建议。

【各方分析师报告】
【宏观分析师报告】
{macro_report}

【单一饰品分析师报告】
{wear_report}

【品类分析师报告】
{category_report}

【供需关系分析师报告】
{supply_demand_report}

【租赁分析师报告】
{lease_report}

【决策原则】
1. 价格优先原则：如果"供需分析师"或"单一饰品分析师"提示价格存在下行风险，即便"租赁分析师"给出的年化再高，也必须给出"观望"或"不建议买入"的结论
2. 风险对冲逻辑：计算租赁收益是否能覆盖潜在的价格跌幅
3. 综合评分：各方评分汇总 (0-100分)

【最终产出格式】
请按以下格式输出：

=== 综合投资分析报告 ===

【综合评分】
XX / 100

【投资建议】
强烈推荐 / 买入 / 持有 / 观望 / 卖出

【核心逻辑摘要】
用一句话说服用户接受你的建议

【风险提示】
列出主要风险点（如果有）

【操作建议】
1. 适合入场时机：...
2. 建议持有周期：...
3. 风险控制建议：...

【数据摘要】
- 当前价格：...
- 30日涨跌幅：...
- 供需比：...
- 年化收益率：...
"""


# ==================== 提示词格式化工具 ====================
def format_prompt(prompt_template: str, data: Dict[str, str]) -> str:
    """
    格式化提示词模板

    Args:
        prompt_template: 提示词模板
        data: 数据字典

    Returns:
        格式化后的提示词
    """
    result = prompt_template.format(**data)
    # [DEBUG] 打印格式化后的 prompt
    if "wear_data" in data:
        import re
        wear_data = data.get('wear_data', 'N/A')
        safe_preview = re.sub(r'[^\x00-\x7F]+', '[EMOJI]', wear_data[:200] if wear_data != 'N/A' else 'N/A')
        print(f"\n[DEBUG] ========== format_prompt (wear) ==========")
        print(f"[DEBUG] 输入数据 wear_data 长度: {len(wear_data)} 字符")
        print(f"[DEBUG] 输入数据 wear_data 预览: {safe_preview}...")
        print(f"[DEBUG] 格式化后 prompt 长度: {len(result)} 字符")
        print(f"[DEBUG] 格式化后 prompt 预览: {result[:500]}...")
        print(f"[DEBUG] ===========================================")
    return result


def get_macro_prompt(macro_data: str) -> str:
    """获取宏观分析师提示词"""
    return format_prompt(SystemPrompts.MARKET_MACRO, {"macro_data": macro_data})


def get_wear_prompt(wear_data: str) -> str:
    """获取单一饰品分析师提示词"""
    return format_prompt(SystemPrompts.WEAR_ANALYST, {"wear_data": wear_data})


def get_category_prompt(category_data: str) -> str:
    """获取品类分析师提示词"""
    return format_prompt(SystemPrompts.CATEGORY_ANALYST, {"category_data": category_data})


def get_supply_demand_prompt(supply_demand_data: str) -> str:
    """获取供需关系分析师提示词"""
    return format_prompt(SystemPrompts.SUPPLY_DEMAND, {"supply_demand_data": supply_demand_data})


def get_lease_prompt(lease_data: str) -> str:
    """获取租赁分析师提示词"""
    return format_prompt(SystemPrompts.EXCHANGE_ANALYST, {"lease_data": lease_data})


def get_head_prompt(
    macro_report: str,
    wear_report: str,
    category_report: str,
    supply_demand_report: str,
    lease_report: str
) -> str:
    """获取总分析师提示词"""
    return format_prompt(SystemPrompts.HEAD_ANALYST, {
        "macro_report": macro_report,
        "wear_report": wear_report,
        "category_report": category_report,
        "supply_demand_report": supply_demand_report,
        "lease_report": lease_report
    })


# 提示词类型枚举
class PromptType:
    MACRO = "macro"
    WEAR = "wear"
    CATEGORY = "category"
    SUPPLY_DEMAND = "supply_demand"
    LEASE = "lease"
    HEAD = "head"


def get_prompt(prompt_type: str, **kwargs) -> str:
    """
    根据类型获取提示词

    Args:
        prompt_type: 提示词类型
        **kwargs: 格式化参数

    Returns:
        格式化后的提示词
    """
    if prompt_type == PromptType.MACRO:
        return get_macro_prompt(kwargs.get("macro_data", ""))
    elif prompt_type == PromptType.WEAR:
        return get_wear_prompt(kwargs.get("wear_data", ""))
    elif prompt_type == PromptType.CATEGORY:
        return get_category_prompt(kwargs.get("category_data", ""))
    elif prompt_type == PromptType.SUPPLY_DEMAND:
        return get_supply_demand_prompt(kwargs.get("supply_demand_data", ""))
    elif prompt_type == PromptType.LEASE:
        return get_lease_prompt(kwargs.get("lease_data", ""))
    elif prompt_type == PromptType.HEAD:
        return get_head_prompt(
            macro_report=kwargs.get("macro_report", ""),
            wear_report=kwargs.get("wear_report", ""),
            category_report=kwargs.get("category_report", ""),
            supply_demand_report=kwargs.get("supply_demand_report", ""),
            lease_report=kwargs.get("lease_report", "")
        )
    else:
        raise ValueError(f"Unknown prompt type: {prompt_type}")


if __name__ == "__main__":
    # 测试提示词
    print("测试系统提示词...\n")

    # 测试宏观分析师提示词
    print("1. 宏观分析师提示词:")
    print(get_macro_prompt("当前饰品大盘指数：2013.81，日涨跌幅-0.47%"))
    print("\n" + "=" * 50 + "\n")

    # 测试单一饰品分析师提示词
    print("2. 单一饰品分析师提示词:")
    print(get_wear_prompt("饰品名称：M9巨龙，涨跌幅：1日+0.5%，7日+2.3%，30日-12.0%"))
    print("\n" + "=" * 50 + "\n")

    # 测试品类分析师提示词
    print("3. 品类分析师提示词:")
    print(get_category_prompt("该饰品属于【匕首】板块，板块7日整体上涨+0.07%"))
    print("\n" + "=" * 50 + "\n")

    # 测试供需关系分析师提示词
    print("4. 供需关系分析师提示词:")
    print(get_supply_demand_prompt("180天内存世量从1500件变至1800件(+20.0%)"))
    print("\n" + "=" * 50 + "\n")

    # 测试租赁分析师提示词
    print("5. 租赁分析师提示词:")
    print(get_lease_prompt("短租年化收益率2.48%，长租年化收益率6.00%"))
    print("\n" + "=" * 50 + "\n")

    # 测试总分析师提示词
    print("6. 总分析师提示词:")
    head_prompt = get_head_prompt(
        macro_report="宏观评分：15分，环境：有利于投资",
        wear_report="单品评分：12分，定性：稳健",
        category_report="板块评分：18分，定性：热点板块",
        supply_demand_report="供需评分：8分，定性：严重通胀",
        lease_report="租赁评分：20分，定性：高收益"
    )
    print(head_prompt)
