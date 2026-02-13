"""
分析师代理
5+1 专家团 AI 分析师，负责调用 LLM 进行饰品分析
"""

from typing import Dict, Any, Optional, List
import requests
import json
import config
import prompts


class AnalystAgent:
    """分析师基类"""

    def __init__(self):
        """初始化分析师"""
        pass  # 不再存储配置，直接从 config 模块读取

    def call_llm(self, system_prompt: str, user_message: str = "") -> str:
        """
        调用 LLM API

        Args:
            system_prompt: 系统提示词
            user_message: 用户消息

        Returns:
            LLM 返回的内容
        """
        # 每次从 config 模块读取最新配置
        api_key = config.LLM_API_KEY
        base_url = config.LLM_BASE_URL
        model = config.LLM_MODEL

        print(f"[DEBUG] LLM 配置 - API Key: {'***' if api_key and api_key != 'your_llm_api_key_here' else '未配置'}")
        print(f"[DEBUG] LLM 配置 - Base URL: {base_url}")
        print(f"[DEBUG] LLM 配置 - Model: {model}")

        if api_key == "your_llm_api_key_here" or not api_key:
            print("[ERROR] LLM_API_KEY 未配置，返回模拟回复")
            return "【模拟回复】请配置 LLM_API_KEY 后使用"

        headers = {
            "Content-Type": "application/json",
            "Authorization": f"Bearer {api_key}"
        }

        # 构建 API 请求
        payload = {
            "model": model,
            "messages": [
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_message}
            ],
            "temperature": 0.7,
            "max_tokens": 2000
        }

        # 处理 URL
        url = base_url
        if not url.endswith("/chat/completions"):
            url = url.rstrip("/") + "/chat/completions"

        print(f"[DEBUG] LLM 请求 URL: {url}")
        print(f"[DEBUG] LLM 请求超时: {config.REQUEST_TIMEOUT} 秒")

        try:
            response = requests.post(url, headers=headers, json=payload, timeout=config.REQUEST_TIMEOUT)
            print(f"[DEBUG] LLM 响应状态码: {response.status_code}")

            response.raise_for_status()

            result = response.json()
            content = result["choices"][0]["message"]["content"]
            print(f"[DEBUG] LLM 返回内容长度: {len(content)} 字符")
            print(f"[DEBUG] LLM 返回内容预览: {content[:100]}...")
            return content

        except requests.exceptions.Timeout as e:
            print(f"[ERROR] LLM 请求超时: {str(e)}")
            return f"【调用失败】请求超时: {str(e)}"
        except requests.exceptions.HTTPError as e:
            print(f"[ERROR] LLM HTTP 错误: {str(e)}")
            error_response = e.response.text if e.response else "无响应"
            print(f"[ERROR] LLM 错误响应: {error_response}")
            return f"【调用失败】HTTP 错误: {str(e)}"
        except Exception as e:
            print(f"[ERROR] LLM 调用异常: {str(e)}")
            import traceback
            print(f"[ERROR] 详细堆栈: {traceback.format_exc()}")
            return f"【调用失败】{str(e)}"


class MacroAnalyst(AnalystAgent):
    """宏观市场分析师"""

    def analyze(self, macro_data: str) -> str:
        """
        分析宏观市场

        Args:
            macro_data: 格式化后的宏观数据

        Returns:
            分析报告
        """
        # [DEBUG] 打印接收到的宏观数据
        print(f"\n[DEBUG] ========== MacroAnalyst 接收数据 ==========")
        print(f"[DEBUG] macro_data type: {type(macro_data)}")
        print(f"[DEBUG] macro_data length: {len(macro_data)} 字符")
        # 避免打印包含emoji的原始数据，只打印基本信息
        print(f"[DEBUG] macro_data content preview: {macro_data[:100]}...")
        print(f"[DEBUG] ===========================================")

        prompt = prompts.get_macro_prompt(macro_data)

        # [DEBUG] 打印生成的 prompt
        print(f"\n[DEBUG] ========== MacroAnalyst Prompt ==========")
        print(f"[DEBUG] prompt length: {len(prompt)} 字符")
        print(f"[DEBUG] prompt preview (first 200 chars): {prompt[:200]}...")
        print(f"[DEBUG] ===========================================")

        return self.call_llm(prompt)


class WearAnalyst(AnalystAgent):
    """单一饰品分析师"""

    def analyze(self, wear_data: str) -> str:
        """
        分析单品

        Args:
            wear_data: 格式化后的单品数据

        Returns:
            分析报告
        """
        print(f"\n[DEBUG] ========== WearAnalyst.analyze ==========")
        print(f"[DEBUG] wear_data 长度: {len(wear_data)} 字符")
        # 避免打印包含emoji的内容
        import re
        safe_preview = re.sub(r'[^\x00-\x7F]+', '[EMOJI]', wear_data[:150] if wear_data else 'None')
        print(f"[DEBUG] wear_data 预览: {safe_preview}...")
        print(f"[DEBUG] =========================================")

        prompt = prompts.get_wear_prompt(wear_data)
        return self.call_llm(prompt)


class CategoryAnalyst(AnalystAgent):
    """品类分析师"""

    def analyze(self, category_data: str) -> str:
        """
        分析品类

        Args:
            category_data: 格式化后的品类数据

        Returns:
            分析报告
        """
        prompt = prompts.get_category_prompt(category_data)
        return self.call_llm(prompt)


class SupplyDemandAnalyst(AnalystAgent):
    """供需关系分析师"""

    def analyze(self, supply_demand_data: str) -> str:
        """
        分析供需关系

        Args:
            supply_demand_data: 格式化后的供需数据

        Returns:
            分析报告
        """
        prompt = prompts.get_supply_demand_prompt(supply_demand_data)
        return self.call_llm(prompt)


class LeaseAnalyst(AnalystAgent):
    """租赁分析师"""

    def analyze(self, lease_data: str) -> str:
        """
        分析租赁情况

        Args:
            lease_data: 格式化后的租赁数据

        Returns:
            分析报告
        """
        prompt = prompts.get_lease_prompt(lease_data)
        return self.call_llm(prompt)


class HeadAnalyst(AnalystAgent):
    """总分析师（决策层）"""

    def analyze(
        self,
        macro_report: str,
        wear_report: str,
        category_report: str,
        supply_demand_report: str,
        lease_report: str
    ) -> str:
        """
        综合分析并给出最终建议

        Args:
            macro_report: 宏观分析师报告
            wear_report: 单品分析师报告
            category_report: 品类分析师报告
            supply_demand_report: 供需分析师报告
            lease_report: 租赁分析师报告

        Returns:
            最终分析报告
        """
        prompt = prompts.get_head_prompt(
            macro_report=macro_report,
            wear_report=wear_report,
            category_report=category_report,
            supply_demand_report=supply_demand_report,
            lease_report=lease_report
        )
        return self.call_llm(prompt)


class AnalystTeam:
    """分析师团队管理器"""

    def __init__(self):
        """初始化分析师团队"""
        self.macro = MacroAnalyst()
        self.wear = WearAnalyst()
        self.category = CategoryAnalyst()
        self.supply_demand = SupplyDemandAnalyst()
        self.lease = LeaseAnalyst()
        self.head = HeadAnalyst()

    def analyze_item(self, formatted_data: Dict[str, str]) -> Dict[str, str]:
        """
        完整分析一个饰品

        Args:
            formatted_data: 格式化后的数据 {
                "macro": 宏观数据,
                "wear": 单品数据,
                "category": 品类数据,
                "supply_demand": 供需数据,
                "lease": 租赁数据
            }

        Returns:
            所有分析师的报告 {
                "macro": 宏观报告,
                "wear": 单品报告,
                "category": 品类报告,
                "supply_demand": 供需报告,
                "lease": 租赁报告,
                "head": 最终报告
            }
        """
        reports = {}

        # [DEBUG] 打印传入的格式化数据
        print(f"\n[DEBUG] ========== AnalystTeam.analyze_item ==========")
        print(f"[DEBUG] formatted_data keys: {list(formatted_data.keys())}")
        for key, value in formatted_data.items():
            # 避免打印包含emoji的内容
            safe_preview = value[:80] if value else 'None'
            # 替换emoji字符
            import re
            safe_preview = re.sub(r'[^\x00-\x7F]+', '[EMOJI]', safe_preview)
            print(f"[DEBUG]   {key}: length={len(value) if value else 0}, preview={safe_preview}...")
        print(f"[DEBUG] =============================================")

        # 并行调用各个分析师（按顺序执行以便观察进度）
        reports["macro"] = self.macro.analyze(formatted_data.get("macro", ""))
        reports["wear"] = self.wear.analyze(formatted_data.get("wear", ""))
        reports["category"] = self.category.analyze(formatted_data.get("category", ""))
        reports["supply_demand"] = self.supply_demand.analyze(formatted_data.get("supply_demand", ""))
        reports["lease"] = self.lease.analyze(formatted_data.get("lease", ""))

        # [DEBUG] 打印各分析师报告长度
        print(f"\n[DEBUG] ========== AnalystTeam 报告结果 ==========")
        for key, value in reports.items():
            print(f"[DEBUG]   {key}: length={len(value) if value else 0}")
        print(f"[DEBUG] ===========================================")

        # 总分析师综合
        reports["head"] = self.head.analyze(
            macro_report=reports["macro"],
            wear_report=reports["wear"],
            category_report=reports["category"],
            supply_demand_report=reports["supply_demand"],
            lease_report=reports["lease"]
        )

        return reports

    def get_full_markdown_report(self, reports: Dict[str, str]) -> str:
        """
        生成完整的 Markdown 格式报告

        Args:
            reports: 分析师报告字典

        Returns:
            Markdown 格式报告
        """
        lines = []
        lines.append("# CS2 饰品投资分析报告")
        lines.append("")
        lines.append("---")
        lines.append("")

        # 各专家报告
        lines.append("## 专家团队分析")
        lines.append("")

        for analyst_name, report in reports.items():
            if analyst_name == "head":
                continue  # 跳过总分析师，最后单独展示

            name_cn = {
                "macro": "宏观市场分析师",
                "wear": "单一饰品分析师",
                "category": "品类分析师",
                "supply_demand": "供需关系分析师",
                "lease": "租赁分析师"
            }.get(analyst_name, analyst_name)

            lines.append(f"### {name_cn}")
            lines.append("")
            lines.append(report)
            lines.append("")
            lines.append("---")
            lines.append("")

        # 总分析师报告
        lines.append("## 最终投资建议")
        lines.append("")
        lines.append(reports["head"])
        lines.append("")

        return "\n".join(lines)


# 便捷的单例访问函数
_team_instance = None


def get_team() -> AnalystTeam:
    """获取分析师团队单例"""
    global _team_instance
    if _team_instance is None:
        _team_instance = AnalystTeam()
    return _team_instance


if __name__ == "__main__":
    # 测试代码
    print("测试分析师代理...\n")

    # 模拟测试数据
    test_data = {
        "macro": "当前饰品大盘指数：2013.81，日涨跌幅-0.47%，市场情绪等级：活跃 (活跃)，今日在线人数：120万，峰值：155万。",
        "wear": "饰品名称：★ M9 Bayonet | 巨龙传说 (略有磨损)，涨跌幅：1日+0.5%, 7日+2.3%, 30日-12.0%，**[价格下行]**：30日跌幅超过10%，存在价格下行风险，近期成交量：15件，BUFF平台：在售89件，求购12件，供需比7.4:1，卖压较重，流动性评分中等。",
        "category": "该饰品属于【匕首】板块，板块7日整体上涨+0.07%，资金呈现净流入状态，该品类总市值：257248.19万元。",
        "supply_demand": "180天内存世量从1500件变至1800件(+20.0%)，**[风险警告]**：库存增长率超过15%，存在严重通胀风险。",
        "lease": "短租年化收益率2.48%，长租年化收益率6.00%，(高收益)，过去90天在租数量呈上升趋势，租赁需求旺盛，建议过户价：¥1250。"
    }

    # 创建团队
    team = AnalystTeam()

    print("【提示】请先在 config.py 中配置 LLM_API_KEY 以使用真实 AI 分析")
    print("当前使用模拟模式...\n")

    # 分析饰品
    reports = team.analyze_item(test_data)

    print("=" * 60)
    print("宏观分析师报告:")
    print(reports["macro"])
    print("\n" + "=" * 60)
    print("单品分析师报告:")
    print(reports["wear"])
    print("\n" + "=" * 60)
    print("品类分析师报告:")
    print(reports["category"])
    print("\n" + "=" * 60)
    print("供需分析师报告:")
    print(reports["supply"])
    print("\n" + "=" * 60)
    print("租赁分析师报告:")
    print(reports["lease"])
    print("\n" + "=" * 60)
    print("总分析师报告:")
    print(reports["head"])

    # 生成完整报告
    print("\n" + "=" * 60)
    print("完整 Markdown 报告:")
    print("\n")
    print(team.get_full_markdown_report(reports))
