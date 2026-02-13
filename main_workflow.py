"""
CS-Analyst Pro 主工作流
整合 API 客户端、数据格式化器和数据库管理器
"""

from typing import Dict, Any, Optional
from datetime import datetime

import csqaq_client
import data_formatter
import db_manager
import cache_manager


class CSAnalystWorkflow:
    """CS-Analyst Pro 主工作流类"""

    def __init__(self):
        """初始化工作流"""
        self.client = csqaq_client.get_client()
        self.db = db_manager.get_db()
        self.cache = cache_manager.get_cache_manager()
        self.formatter = data_formatter.DataFormatter

    def fetch_with_cache(
        self,
        template_id: int,
        category: cache_manager.CacheCategory,
        fetch_func
    ) -> Optional[Dict[str, Any]]:
        """
        带缓存的数据获取

        Args:
            template_id: 饰品模板 ID
            category: 数据类别
            fetch_func: 数据获取函数

        Returns:
            数据字典
        """
        return self.cache.get_or_fetch(template_id, category, fetch_func)

    def get_formatted_data(self, template_id: int) -> Dict[str, str]:
        """
        获取格式化后的分析数据

        Args:
            template_id: 饰品模板 ID

        Returns:
            {
                "macro": 宏观数据描述,
                "wear": 单品数据描述,
                "category": 品类数据描述,
                "supply_demand": 供需数据描述,
                "lease": 租赁数据描述
            }
        """
        result = {}

        # 获取宏观数据（全局数据，不依赖 template_id）
        macro_data = self.fetch_with_cache(
            template_id=0,  # 宏观数据使用固定 ID
            category=cache_manager.CacheCategory.MACRO,
            fetch_func=self.client.fetch_current_data
        )

        # [DEBUG] 打印原始宏观数据结构
        print(f"\n[DEBUG] ========== 宏观数据原始结构 ==========")
        if macro_data:
            print(f"[DEBUG] macro_data type: {type(macro_data)}")
            print(f"[DEBUG] macro_data keys: {list(macro_data.keys()) if isinstance(macro_data, dict) else 'N/A'}")
            if "data" in macro_data:
                data_content = macro_data["data"]
                print(f"[DEBUG] data keys: {list(data_content.keys()) if isinstance(data_content, dict) else 'N/A'}")
                # 打印关键字段
                print(f"[DEBUG] sub_index_data: {data_content.get('sub_index_data', 'MISSING')}")
                print(f"[DEBUG] greedy_status: {data_content.get('greedy_status', 'MISSING')}")
                print(f"[DEBUG] online_number: {data_content.get('online_number', 'MISSING')}")
                print(f"[DEBUG] chg_type_data: {data_content.get('chg_type_data', 'MISSING')}")
            else:
                print(f"[DEBUG] 宏观数据中没有 'data' 字段")
        else:
            print(f"[DEBUG] macro_data is None or empty")
        print(f"[DEBUG] =====================================")

        # 获取单品信息
        item_info = self.fetch_with_cache(
            template_id=template_id,
            category=cache_manager.CacheCategory.WEAR,
            fetch_func=lambda: self.client.fetch_item_info(template_id)
        )

        # 获取库存统计
        statistic_data = self.fetch_with_cache(
            template_id=template_id,
            category=cache_manager.CacheCategory.STATISTIC,
            fetch_func=lambda: self.client.fetch_item_statistic(template_id)
        )

        # 获取租赁数据
        lease_data = self.fetch_with_cache(
            template_id=template_id,
            category=cache_manager.CacheCategory.LEASE,
            fetch_func=lambda: self.client.fetch_lease_data(template_id)
        )

        # 获取跨平台价格（供需分析用）
        buff_price = self.fetch_with_cache(
            template_id=template_id,
            category=cache_manager.CacheCategory.BUFF_PRICE,
            fetch_func=lambda: self.client.fetch_chart_data(
                template_id=template_id,
                platform=1,
                key="sell_price",
                period=30
            )
        )

        yyyp_price = self.fetch_with_cache(
            template_id=template_id,
            category=cache_manager.CacheCategory.YYYP_PRICE,
            fetch_func=lambda: self.client.fetch_chart_data(
                template_id=template_id,
                platform=2,
                key="sell_price",
                period=30
            )
        )

        # 获取跨平台在售数量（供需分析用）
        buff_sell_num = self.fetch_with_cache(
            template_id=template_id,
            category=cache_manager.CacheCategory.STATISTIC,  # 复用 STATISTIC 类别
            fetch_func=lambda: self.client.fetch_chart_data(
                template_id=template_id,
                platform=1,
                key="sell_num",
                period=30
            )
        )

        yyyp_sell_num = self.fetch_with_cache(
            template_id=template_id,
            category=cache_manager.CacheCategory.SUPPLY_DEMAND,  # 使用 SUPPLY_DEMAND 类别
            fetch_func=lambda: self.client.fetch_chart_data(
                template_id=template_id,
                platform=2,
                key="sell_num",
                period=30
            )
        )

        # 获取 Steam 成交量（供需分析用）
        turnover_data = self.fetch_with_cache(
            template_id=template_id,
            category=cache_manager.CacheCategory.CATEGORY,  # 复用 CATEGORY 类别
            fetch_func=lambda: self.client.fetch_chart_data(
                template_id=template_id,
                platform=3,
                key="turnover_number",
                period=30
            )
        )

        # 更新饰品索引（如果获取到了单品信息）
        if item_info and "data" in item_info:
            item_data = item_info["data"]
            self.db.upsert_item(
                template_id=template_id,
                name=item_data.get("name", ""),
                market_hash_name=item_data.get("market_hash_name"),
                icon_url=item_data.get("icon_url")
            )

        # 格式化所有数据
        # 获取饰品类型
        item_type = ""
        if item_info and "data" in item_info:
            if "goods_info" in item_info["data"]:
                item_type = item_info["data"]["goods_info"].get("type_localized_name", "未知")
            else:
                item_type = item_info["data"].get("type_localized_name", item_info["data"].get("type", "未知"))

        # 格式化宏观数据并打印
        result["macro"] = self.formatter.format_macro_data(macro_data)
        print(f"\n[DEBUG] ========== 格式化结果 ==========")
        print(f"[DEBUG] formatted macro_data: {result['macro']}")
        print(f"[DEBUG] ===============================")
        result["wear"] = self.formatter.format_wear_data(item_info)
        result["category"] = self.formatter.format_category_data(macro_data, item_type)
        result["supply_demand"] = self.formatter.format_supply_demand_data(
            statistic_data, buff_price, yyyp_price,
            buff_sell_num, yyyp_sell_num, turnover_data
        )
        result["lease"] = self.formatter.format_lease_data(lease_data)

        return result

    def get_raw_data(self, template_id: int) -> Dict[str, Any]:
        """
        获取原始 JSON 数据

        Args:
            template_id: 饰品模板 ID

        Returns:
            原始数据字典
        """
        return {
            "template_id": template_id,
            "macro": self.client.fetch_current_data(),
            "info": self.client.fetch_item_info(template_id),
            "statistic": self.client.fetch_item_statistic(template_id),
            "lease": self.client.fetch_lease_data(template_id),
            "buff_price": self.client.fetch_chart_data(template_id, platform=1, key="sell_price"),
            "yyyp_price": self.client.fetch_chart_data(template_id, platform=2, key="sell_price")
        }

    def clear_cache(self, template_id: Optional[int] = None, memory_only: bool = False):
        """
        清除缓存

        Args:
            template_id: 饰品模板 ID，None 表示清除所有
            memory_only: 是否只清除内存缓存
        """
        if template_id is None:
            # 清除所有缓存
            self.cache.clear_memory_cache()
            if not memory_only:
                self.cache.clear_old_database_cache(days=0)
        else:
            # 清除指定饰品的缓存
            for category in cache_manager.CacheCategory:
                self.cache.invalidate(template_id, category)

    def get_cache_stats(self) -> Dict[str, Any]:
        """
        获取缓存统计信息

        Returns:
            缓存统计字典
        """
        return self.cache.get_stats()

    def refresh_item_data(self, template_id: int):
        """
        使指定饰品的所有缓存失效，强制下次重新获取

        Args:
            template_id: 饰品模板 ID
        """
        self.clear_cache(template_id)
        # 更新饰品最后分析时间
        self.db.update_analyzed_time(template_id)


# 便捷的单例访问函数
_workflow_instance = None


def get_workflow() -> CSAnalystWorkflow:
    """获取工作流单例"""
    global _workflow_instance
    if _workflow_instance is None:
        _workflow_instance = CSAnalystWorkflow()
    return _workflow_instance


if __name__ == "__main__":
    # 测试代码
    print("测试 CS-Analyst Pro 主工作流...\n")

    workflow = CSAnalystWorkflow()

    # 测试获取市场宏观数据
    print("=" * 50)
    print("获取市场宏观数据...")
    macro_data = workflow.client.fetch_current_data()
    if macro_data:
        formatted = workflow.formatter.format_macro_data(macro_data)
        print(f"格式化结果: {formatted}")
    else:
        print("获取失败，请检查 API Key")

    # 测试饰品数据（需要真实的 template_id）
    # template_id = 123456
    # print(f"\n获取饰品 {template_id} 数据...")
    # formatted_data = workflow.get_formatted_data(template_id)
    # for key, value in formatted_data.items():
    #     print(f"\n{key.upper()}:")
    #     print(value)

    # 测试数据库统计
    print("\n" + "=" * 50)
    print("数据库统计:")
    stats = workflow.db.get_stats()
    for key, value in stats.items():
        print(f"  {key}: {value}")
