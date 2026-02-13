"""
CSQAQ API 客户端
负责与 CSQAQ API 进行交互，获取饰品相关数据
"""

import requests
import time
import json
from typing import Optional, Dict, Any
import config


class CSQAQClient:
    """CSQAQ API 客户端类"""

    def __init__(self, api_key: str = None, base_url: str = None):
        """
        初始化客户端

        Args:
            api_key: CSQAQ API Key，默认从 config 读取
            base_url: API 基础 URL，默认从 config 读取
        """
        self.api_key = api_key or config.CSQAQ_API_KEY
        self.base_url = (base_url or config.CSQAQ_BASE_URL).rstrip('/')
        self.timeout = config.REQUEST_TIMEOUT
        self.max_retries = config.MAX_RETRIES

    def _request(self, endpoint: str, params: Optional[Dict[str, Any]] = None) -> Optional[Dict[str, Any]]:
        """
        执行 HTTP GET 请求，带重试机制

        Args:
            endpoint: API 端点 (如 /api/v1/current_data)
            params: 查询参数

        Returns:
            API 返回的 JSON 数据，失败返回 None
        """
        url = f"{self.base_url}{endpoint}"
        headers = {"ApiToken": self.api_key}

        for attempt in range(self.max_retries):
            try:
                response = requests.get(
                    url,
                    headers=headers,
                    params=params,
                    timeout=self.timeout
                )
                response.raise_for_status()
                return response.json()

            except requests.exceptions.RequestException as e:
                if attempt == self.max_retries - 1:
                    print(f"请求失败 (重试 {attempt + 1}/{self.max_retries}): {e}")
                    return None
                time.sleep(2 ** attempt)  # 指数退避

        return None

    def _request_post(self, endpoint: str, json_data: Optional[Dict[str, Any]] = None) -> Optional[Dict[str, Any]]:
        """
        执行 HTTP POST 请求，带重试机制

        Args:
            endpoint: API 端点
            json_data: JSON 请求体

        Returns:
            API 返回的 JSON 数据，失败返回 None
        """
        url = f"{self.base_url}{endpoint}"
        headers = {"ApiToken": self.api_key, "Content-Type": "application/json"}

        for attempt in range(self.max_retries):
            try:
                response = requests.post(
                    url,
                    headers=headers,
                    json=json_data,
                    timeout=self.timeout
                )
                response.raise_for_status()
                return response.json()

            except requests.exceptions.RequestException as e:
                if attempt == self.max_retries - 1:
                    print(f"POST 请求失败 (重试 {attempt + 1}/{self.max_retries}): {e}")
                    return None
                time.sleep(2 ** attempt)  # 指数退避

        return None

    def fetch_current_data(self) -> Optional[Dict[str, Any]]:
        """
        获取当前市场数据

        API 端点: /api/v1/current_data

        Returns:
            包含市场指数、情绪等级、在线人数等数据
        """
        return self._request("/api/v1/current_data")

    def fetch_item_info(self, template_id: int) -> Optional[Dict[str, Any]]:
        """
        获取单品详细信息

        API 端点: /api/v1/info/good

        Args:
            template_id: 饰品模板 ID

        Returns:
            包含价格走势、涨跌幅、成交量等数据
        """
        # API 参数名是 id，不是 template_id
        return self._request("/api/v1/info/good", params={"id": template_id})

    def fetch_item_statistic(self, template_id: int) -> Optional[Dict[str, Any]]:
        """
        获取单品库存统计数据

        API 端点: /api/v1/info/good/statistic

        Args:
            template_id: 饰品模板 ID

        Returns:
            包含 180 天存世量历史数据
        """
        # API 参数名是 id，不是 template_id
        return self._request("/api/v1/info/good/statistic", params={"id": template_id})

    def fetch_chart_data(self, template_id: int, platform: int = 1, key: str = "sell_price", period: int = 30) -> Optional[Dict[str, Any]]:
        """
        获取图表数据（价格、租赁等）

        API 端点: /api/v1/info/chart (POST)

        Args:
            template_id: 饰品模板 ID
            platform: 平台 ID (1=Buff, 2=悠悠有品, 3=Steam)
            key: 数据类型
                - sell_price: 出售价
                - buy_price: 求购价
                - sell_num: 在售数量
                - buy_num: 求购数量
                - lease_num: 在租数量 (仅 platform=2)
                - short_lease_price: 短租租金 (仅 platform=2)
                - long_lease_price: 长租租金 (仅 platform=2)
                - lease_annual: 短租收益率 (仅 platform=2)
                - long_lease_annual: 长租收益率 (仅 platform=2)
                - transfer_price: 租赁过户价 (仅 platform=2)
                - turnover_number: 日成交量 (仅 platform=3)
            period: 查询周期 (7/15/30/90/180/365/1095)

        Returns:
            包含平台价格数据或租赁数据
            {
                "code": int,
                "msg": str,
                "data": {
                    "timestamp": [时间戳数组],
                    "main_data": [数据值数组],
                    "num_data": [数量数组, 仅sell_price时返回]
                }
            }
        """
        # chart 接口是 POST 请求
        json_data = {
            "good_id": template_id,
            "key": key,
            "platform": platform,
            "period": period,
            "style": "all_style"
        }
        return self._request_post("/api/v1/info/chart", json_data=json_data)

    def fetch_lease_data(self, template_id: int) -> Optional[Dict[str, Any]]:
        """
        获取完整租赁相关数据 (从 good.md 获取基础数据，从 chart.md 获取趋势数据)

        Args:
            template_id: 饰品模板 ID

        Returns:
            包含租赁年化收益率、过户价、在租数量等数据
            {
                "basic": {  # from good.md
                    "yyyp_lease_num": 在租数量,
                    "yyyp_transfer_price": 过户底价,
                    "yyyp_lease_price": 短租价格,
                    "yyyp_long_lease_price": 长租价格,
                    "yyyp_lease_annual": 短租年收益率,
                    "yyyp_long_lease_annual": 长租年收益率
                },
                "trend": {  # from chart.md
                    "lease_num_history": 在租数量历史,
                    "short_lease_price_history": 短租价格历史,
                    "long_lease_price_history": 长租价格历史,
                    "lease_annual_history": 短租收益率历史,
                    "long_lease_annual_history": 长租收益率历史
                }
            }
        """
        # 获取基础租赁数据 (从 good.md)
        item_info = self.fetch_item_info(template_id)
        basic_data = {}
        if item_info and "data" in item_info and "goods_info" in item_info["data"]:
            goods_info = item_info["data"]["goods_info"]
            basic_data = {
                "yyyp_lease_num": goods_info.get("yyyp_lease_num"),
                "yyyp_transfer_price": goods_info.get("yyyp_transfer_price"),
                "yyyp_lease_price": goods_info.get("yyyp_lease_price"),
                "yyyp_long_lease_price": goods_info.get("yyyp_long_lease_price"),
                "yyyp_lease_annual": goods_info.get("yyyp_lease_annual"),
                "yyyp_long_lease_annual": goods_info.get("yyyp_long_lease_annual")
            }

        # 获取趋势数据 (从 chart.md, platform=2 悠悠有品)
        trend_data = {
            "lease_num_history": self.fetch_chart_data(template_id, platform=2, key="lease_num", period=90),
            "short_lease_price_history": self.fetch_chart_data(template_id, platform=2, key="short_lease_price", period=90),
            "long_lease_price_history": self.fetch_chart_data(template_id, platform=2, key="long_lease_price", period=90),
            "lease_annual_history": self.fetch_chart_data(template_id, platform=2, key="lease_annual", period=90),
            "long_lease_annual_history": self.fetch_chart_data(template_id, platform=2, key="long_lease_annual", period=90)
        }

        return {
            "basic": basic_data,
            "trend": trend_data
        }

    def fetch_cross_platform_prices(self, template: int) -> Dict[str, Optional[Dict[str, Any]]]:
        """
        获取跨平台价格数据

        Args:
            template_id: 饰品模板 ID

        Returns:
            {
                "buff": Buff 平台数据,
                "yyyp": 悠悠有品平台数据
            }
        """
        return {
            "buff": self.fetch_chart_data(template, platform=1, type=1),
            "yyyp": self.fetch_chart_data(template, platform=2, type=1)
        }

    def fetch_search_suggest(self, text: str) -> Optional[Dict[str, Any]]:
        """
        联想查询饰品的ID信息

        API 端点: /api/v1/search/suggest

        支持特殊关键词联想：
        - 皮肤类：二西莫夫(高达)、黑色魅影(大姐姐)、炽热之炎(火沙鹰)、巨龙传说(龙狙)等
        - 武器类：SSG 08(鸟狙)、加利尔 AR(咖喱)、MAC-10(吹风机)、AWP(大狙)等
        - 职业哥类：Twistzz(总监)、frozen(寒王)、electronic(电子哥)等
        - 战队类：Astralis(A队)、TYLOO(天禄)、Spirit(绿龙)等
        - 常规类：久经沙场(酒精)、StatTrak™(暗金)、原皮/原版/无涂装等

        Args:
            text: 饰品名联想查询关键字

        Returns:
            {
                "code": int,
                "msg": str,
                "data": [
                    {"id": "good_id", "value": "饰品中文名"}
                ]
            }
        """
        return self._request("/api/v1/search/suggest", params={"text": text})

    def fetch_all_item_data(self, template_id: int) -> Dict[str, Any]:
        """
        获取单品的所有相关数据

        Args:
            template_id: 饰品模板 ID

        Returns:
            包含所有数据的字典
        """
        result = {
            "template_id": template_id,
            "info": self.fetch_item_info(template_id),
            "statistic": self.fetch_item_statistic(template_id),
            "lease": self.fetch_lease_data(template_id),
            "prices": self.fetch_cross_platform_prices(template_id)
        }
        return result


# 便捷的单例访问函数
_client_instance = None


def get_client() -> CSQAQClient:
    """获取客户端单例（每次都使用最新配置）"""
    # 每次创建新客户端，使用最新的配置
    return CSQAQClient()


if __name__ == "__main__":
    # 测试代码
    client = CSQAQClient()

    print("测试获取市场数据...")
    current_data = client.fetch_current_data()
    if current_data:
        print(json.dumps(current_data, indent=2, ensure_ascii=False)[:500])

    # 测试单品数据 (需要真实的 template_id)
    # template_id = 123456
    # print(f"\n测试获取单品数据 {template_id}...")
    # item_data = client.fetch_item_info(template_id)
    # if item_data:
    #     print(json.dumps(item_data, indent=2, ensure_ascii=False)[:500])
