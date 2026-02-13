"""
CS-Analyst Pro 完整工作流
整合数据获取、格式化、缓存和 AI 分析
"""

from typing import Dict, Any, Optional
import json
from datetime import datetime

import main_workflow
import analyst_agents
import db_manager


class FullAnalysisWorkflow:
    """完整分析工作流"""

    def __init__(self):
        """初始化工作流"""
        self.data_workflow = main_workflow.get_workflow()
        self.analyst_team = analyst_agents.get_team()
        self.db = db_manager.get_db()

    def analyze_by_template_id(self, template_id: int) -> Dict[str, Any]:
        """
        根据模板 ID 完整分析饰品

        Args:
            template_id: 饰品模板 ID

        Returns:
            完整分析结果 {
                "template_id": 模板 ID,
                "item_name": 饰品名称,
                "formatted_data": 格式化数据,
                "analyst_reports": 分析师报告,
                "final_report": 最终报告,
                "score": 综合评分,
                "verdict": 投资建议,
                "created_at": 创建时间
            }
        """
        print(f"\n{'='*60}")
        print(f"开始分析饰品 template_id={template_id}")
        print(f"{'='*60}")
        print(f"【1/4】获取饰品 {template_id} 数据...")

        # 1. 获取格式化数据（带缓存）
        formatted_data = self.data_workflow.get_formatted_data(template_id)

        # 打印格式化数据用于调试
        print(f"\n[DEBUG] 格式化数据预览:")
        for key, value in formatted_data.items():
            preview = value[:100] if value else "空"
            print(f"  - {key}: {preview}...")
            print(f"    (完整长度: {len(value) if value else 0} 字符)")

        # 获取饰品名称
        item_name = "未知饰品"
        if "wear" in formatted_data:
            wear_data = formatted_data["wear"]
            if "饰品名称：" in wear_data:
                # 提取饰品名称
                start_idx = wear_data.find("饰品名称：") + 5
                end_idx = wear_data.find("，", start_idx)
                if end_idx > start_idx:
                    item_name = wear_data[start_idx:end_idx]

        print(f"\n  [OK] 饰品名称：{item_name}")
        print(f"【2/4】调用 AI 专家团队分析...")

        # 2. 调用分析师团队
        try:
            # [DEBUG] 打印格式化数据，检查 wear 数据
            print(f"\n[DEBUG] ========== 格式化数据检查 ==========")
            for key, value in formatted_data.items():
                # 避免打印包含emoji的内容，替换为占位符
                import re
                if value:
                    # 替换emoji字符
                    safe_preview = re.sub(r'[^\x00-\x7F]+', '[EMOJI]', value[:100])
                else:
                    safe_preview = 'None'
                print(f"[DEBUG] {key}: length={len(value) if value else 0}, content={safe_preview}...")
            print(f"[DEBUG] =====================================")

            reports = self.analyst_team.analyze_item(formatted_data)
        except Exception as e:
            print(f"[ERROR] 分析师团队调用失败: {str(e)}")
            import traceback
            print(f"[ERROR] 详细堆栈: {traceback.format_exc()}")
            # 返回错误报告
            reports = {
                "macro": f"【调用失败】{str(e)}",
                "wear": f"【调用失败】{str(e)}",
                "category": f"【调用失败】{str(e)}",
                "supply_demand": f"【调用失败】{str(e)}",
                "lease": f"【调用失败】{str(e)}",
                "head": f"【调用失败】{str(e)}"
            }

        # 打印各分析师报告预览
        print(f"\n[DEBUG] 分析师报告预览:")
        for key, value in reports.items():
            preview = value[:150] if value else "空"
            print(f"  - {key}: {preview}...")

        print("\n  [OK] 宏观分析师完成")
        print("  [OK] 单品分析师完成")
        print("  [OK] 品类分析师完成")
        print("  [OK] 供需分析师完成")
        print("  [OK] 租赁分析师完成")
        print("  [OK] 总分析师综合完成")

        # 3. 生成完整 Markdown 报告
        print(f"【3/4】生成分析报告...")
        full_markdown = self.analyst_team.get_full_markdown_report(reports)

        # 4. 解析综合评分和投资建议
        print(f"【4/4】解析分析结果...")
        score, verdict = self._parse_final_report(reports["head"])

        print(f"  [OK] 综合评分：{score}/100")
        print(f"  [OK] 投资建议：{verdict}")

        # 5. 保存到数据库
        self.db.save_report(
            template_id=template_id,
            score=score,
            verdict=verdict,
            full_markdown=full_markdown,
            analyst_reports=reports
        )
        self.db.update_analyzed_time(template_id)

        print(f"  [OK] 报告已保存到数据库")

        return {
            "template_id": template_id,
            "item_name": item_name,
            "formatted_data": formatted_data,
            "analyst_reports": reports,
            "final_report": full_markdown,
            "score": score,
            "verdict": verdict,
            "created_at": datetime.now().replace(microsecond=0).isoformat()
        }

    def _parse_final_report(self, head_report: str) -> tuple[int, str]:
        """
        解析总分析师报告中的评分和建议

        Args:
            head_report: 总分析师报告

        Returns:
            (评分, 投资建议)
        """
        score = 50  # 默认评分
        verdict = "观望"  # 默认建议

        # 尝试从报告中提取评分
        if "综合评分" in head_report or "评分" in head_report:
            lines = head_report.split("\n")
            for line in lines:
                if "评分" in line and "/" in line:
                    try:
                        # 提取数字
                        import re
                        match = re.search(r"(\d+)\s*/\s*100", line)
                        if match:
                            score = int(match.group(1))
                            break
                    except:
                        pass

        # 尝试提取投资建议
        if "投资建议" in head_report:
            lines = head_report.split("\n")
            for line in lines:
                if "投资建议" in line:
                    if "强烈推荐" in line:
                        verdict = "强烈推荐"
                    elif "买入" in line:
                        verdict = "买入"
                    elif "持有" in line:
                        verdict = "持有"
                    elif "观望" in line:
                        verdict = "观望"
                    elif "卖出" in line:
                        verdict = "卖出"
                    break

        return score, verdict

    def get_saved_report(self, template_id: int) -> Optional[Dict[str, Any]]:
        """
        获取已保存的分析报告

        Args:
            template_id: 饰品模板 ID

        Returns:
            已保存的报告，不存在返回 None
        """
        return self.db.get_latest_report(template_id)

    def get_report_history(self, template_id: int, limit: int = 10) -> list:
        """
        获取分析报告历史

        Args:
            template_id: 饰品模板 ID
            limit: 返回数量限制

        Returns:
            历史报告列表
        """
        return self.db.get_report_history(template_id, limit)

    def export_report_to_file(self, result: Dict[str, Any], file_path: str = None):
        """
        导出分析报告到文件

        Args:
            result: 分析结果
            file_path: 文件路径，默认为 template_id_report.md
        """
        if file_path is None:
            file_path = f"{result['template_id']}_report.md"

        with open(file_path, "w", encoding="utf-8") as f:
            f.write(result["final_report"])

        print(f"报告已导出到：{file_path}")

    def export_result_to_json(self, result: Dict[str, Any], file_path: str = None):
        """
        导出完整分析结果到 JSON 文件

        Args:
            result: 分析结果
            file_path: 文件路径，默认为 template_id_result.json
        """
        if file_path is None:
            file_path = f"{result['template_id']}_result.json"

        with open(file_path, "w", encoding="utf-8") as f:
            json.dump(result, f, ensure_ascii=False, indent=2)

        print(f"完整结果已导出到：{file_path}")


# 便捷的单例访问函数
_workflow_instance = None


def get_full_workflow() -> FullAnalysisWorkflow:
    """获取完整工作流单例"""
    global _workflow_instance
    if _workflow_instance is None:
        _workflow_instance = FullAnalysisWorkflow()
    return _workflow_instance


if __name__ == "__main__":
    # 测试代码
    print("CS-Analyst Pro 完整工作流测试\n")
    print("=" * 60)
    print("使用示例：")
    print("=" * 60)
    print("""
    from full_workflow import get_full_workflow

    # 获取工作流实例
    workflow = get_full_workflow()

    # 分析饰品（使用真实的 template_id）
    result = workflow.analyze_by_template_id(123456)

    # 查看结果
    print(f"饰品：{result['item_name']}")
    print(f"评分：{result['score']}/100")
    print(f"建议：{result['verdict']}")

    # 导出报告
    workflow.export_report_to_file(result)
    workflow.export_result_to_json(result)
    """)
