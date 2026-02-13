"""
数据格式化器
将 CSQAQ API 返回的 JSON 数据转换为 AI 智能体可读的自然语言格式
"""

from typing import Optional, Dict, Any, List


class DataFormatter:
    """数据格式化器静态类"""

    # ==================== 宏观市场数据格式化 ====================
    @staticmethod
    def format_macro_data(json_data: Optional[Dict[str, Any]]) -> str:
        """
        格式化宏观市场数据

        Args:
            json_data: /api/v1/current_data 返回的数据

        Returns:
            自然语言描述的宏观数据
        """
        print(f"\n[DEBUG] ========== DataFormatter.format_macro_data 开始 ==========")

        if not json_data or "data" not in json_data:
            print(f"[DEBUG] json_data is None or missing 'data' key")
            print(f"[DEBUG] json_data: {json_data}")
            return "暂无市场宏观数据"

        data = json_data["data"]
        parts = []

        # 饰品综合指数
        print(f"[DEBUG] 检查 sub_index_data...")
        print(f"[DEBUG]   sub_index_data type: {type(data.get('sub_index_data'))}")
        if "sub_index_data" in data and isinstance(data["sub_index_data"], list):
            sub_index = data["sub_index_data"]
            print(f"[DEBUG]   sub_index_data length: {len(sub_index)}")
            print(f"[DEBUG]   sub_index_data content: {sub_index[:3]}...")  # Print first 3 items
            # 查找 id=1 的指数数据
            index_info = next((item for item in sub_index if item.get("id") == 1), None)
            print(f"[DEBUG]   index_info with id=1: {index_info}")
            if index_info:
                # API returns 'market_index' not 'index_value'
                index_value = index_info.get("market_index", index_info.get("index_value", 0))
                chg_rate = index_info.get("chg_rate", 0)
                chg_text = f"+{chg_rate:.2f}%" if chg_rate > 0 else f"{chg_rate:.2f}%"
                parts.append(f"当前饰品大盘指数：{index_value}，日涨跌幅{chg_text}")
                print(f"[DEBUG]   添加指数数据: {parts[-1]}")
            else:
                print(f"[DEBUG]   未找到 id=1 的指数数据")

        # 市场情绪
        print(f"[DEBUG] 检查 greedy_status...")
        greedy_status = data.get("greedy_status")
        print(f"[DEBUG]   greedy_status: {greedy_status}")
        if greedy_status:
            level = greedy_status.get("level", "unknown")
            label = greedy_status.get("label", "未知")
            level_cn = {"high": "活跃", "low": "恐慌", "medium": "平稳"}.get(level, level)
            parts.append(f"市场情绪等级：{label} ({level_cn})")
            print(f"[DEBUG]   添加情绪数据: {parts[-1]}")
        else:
            print(f"[DEBUG]   greedy_status 为空或不存在")

        # 在线人数
        print(f"[DEBUG] 检查 online_number...")
        online_data = data.get("online_number")
        print(f"[DEBUG]   online_number: {online_data}")
        if online_data:
            # API returns 'current_number' and 'today_peak' (not 'current' and 'peak')
            # API values are in units (not 10k units), so divide by 10000
            current = online_data.get("current_number", online_data.get("current", 0)) / 10000
            peak = online_data.get("today_peak", online_data.get("peak", 0)) / 10000
            parts.append(f"今日在线人数：{current:.1f}万，峰值：{peak:.1f}万")
            print(f"[DEBUG]   添加在线人数数据: {parts[-1]}")
        else:
            print(f"[DEBUG]   online_number 为空或不存在")

        print(f"[DEBUG] parts 列表: {parts}")
        print(f"[DEBUG] parts 数量: {len(parts)}")

        if not parts:
            print(f"[DEBUG] 没有提取到任何有效数据")
            return "暂无有效市场宏观数据"

        result = "，".join(parts) + "。"
        print(f"[DEBUG] 格式化结果: {result}")
        print(f"[DEBUG] ========== DataFormatter.format_macro_data 结束 ==========")
        return result

    # ==================== 单品数据格式化 ====================
    @staticmethod
    def format_wear_data(json_data: Optional[Dict[str, Any]]) -> str:
        """
        格式化单品数据

        Args:
            json_data: /api/v1/info/good 返回的数据

        Returns:
            自然语言描述的单品数据
        """
        print(f"\n[DEBUG] ========== DataFormatter.format_wear_data ==========")
        print(f"[DEBUG] json_data is None: {json_data is None}")
        if json_data:
            print(f"[DEBUG] has 'data' key: {'data' in json_data}")

        if not json_data or "data" not in json_data:
            print(f"[DEBUG] Returning '暂无单品数据'")
            print(f"[DEBUG] ==========================================")
            return "暂无单品数据"

        # API 返回的数据结构是 data.goods_info
        data = json_data["data"]
        if "goods_info" in data:
            data = data["goods_info"]
            print(f"[DEBUG] Using goods_info nested data")
        else:
            print(f"[DEBUG] No goods_info found, using data directly")
        # 检查关键字段是否存在
        key_fields = ['name', 'sell_price_rate_1', 'sell_price_rate_7', 'sell_price_rate_30', 'turnover_number', 'buff_sell_num', 'buff_buy_num']
        print(f"[DEBUG] 检查关键字段:")
        for field in key_fields:
            exists = field in data
            value_preview = None
            if exists:
                val = data[field]
                if isinstance(val, (int, float)):
                    value_preview = val
                elif isinstance(val, str):
                    # 避免打印emoji
                    import re
                    value_preview = re.sub(r'[^\x00-\x7F]+', '[EMOJI]', val[:50])
                else:
                    value_preview = str(type(val))
            print(f"[DEBUG]   {field}: {'exists' if exists else 'MISSING'}, value={value_preview}")

        parts = []

        # 饰品名称
        name = data.get("name", "")
        if name:
            parts.append(f"饰品名称：{name}")

        # 涨跌幅数据
        rates = []
        if "sell_price_rate_1" in data:
            rate_1 = data["sell_price_rate_1"]
            rates.append(f"1日{rate_1:+.1f}%")
        if "sell_price_rate_7" in data:
            rate_7 = data["sell_price_rate_7"]
            rates.append(f"7日{rate_7:+.1f}%")
        if "sell_price_rate_30" in data:
            rate_30 = data["sell_price_rate_30"]
            rates.append(f"30日{rate_30:+.1f}%")
        if rates:
            parts.append(f"涨跌幅：{', '.join(rates)}")

        # 30日价格风险预警
        if "sell_price_rate_30" in data:
            rate_30 = data["sell_price_rate_30"]
            if rate_30 < -10:
                parts.append("**[价格下行]**：30日跌幅超过10%，存在价格下行风险")

        # 成交量
        if "turnover_number" in data:
            parts.append(f"近期成交量：{data['turnover_number']}件")

        # BUFF 平台供需比
        buff_sell = data.get("buff_sell_num", 0)
        buff_buy = data.get("buff_buy_num", 0)
        if buff_sell > 0 and buff_buy > 0:
            ratio = buff_sell / buff_buy
            parts.append(f"BUFF平台：在售{buff_sell}件，求购{buff_buy}件，供需比{ratio:.1f}:1")

        # 判断供需压力
        if buff_sell > 0 and buff_buy > 0:
            ratio = buff_sell / buff_buy
            if ratio > 5:
                parts.append("卖压较重，流动性评分中等")
            elif ratio < 1:
                parts.append("供不应求，买盘积极")

        if not parts:
            return "暂无有效单品数据"

        return "，".join(parts) + "。"

    # ==================== 品类数据格式化 ====================
    @staticmethod
    def format_category_data(json_data: Optional[Dict[str, Any]], item_type: str) -> str:
        """
        格式化品类数据

        Args:
            json_data: /api/v1/current_data 返回的数据
            item_type: 饰品所属品类 (如 "匕首", "手套")

        Returns:
            自然语言描述的品类数据
        """
        print(f"\n[DEBUG] ========== DataFormatter.format_category_data ==========")
        print(f"[DEBUG] item_type: {item_type}")

        if not json_data or "data" not in json_data:
            print(f"[DEBUG] json_data is None or missing 'data' key")
            return f"暂无【{item_type}】板块数据"

        data = json_data["data"]
        parts = []

        parts.append(f"该饰品属于【{item_type}】板块")

        # 查找对应品类的数据
        chg_type_data = data.get("chg_type_data", [])
        print(f"[DEBUG] chg_type_data type: {type(chg_type_data)}")
        print(f"[DEBUG] chg_type_data length: {len(chg_type_data) if isinstance(chg_type_data, list) else 'N/A'}")

        if isinstance(chg_type_data, list):
            # 打印所有品类名称，用于调试
            all_types = [item.get("type") for item in chg_type_data if isinstance(item, dict)]
            print(f"[DEBUG] 所有品类: {all_types}")

            category_info = next(
                (item for item in chg_type_data if item.get("type") == item_type),
                None
            )

            print(f"[DEBUG] 找到的品类信息: {category_info}")

            if category_info:
                # 7日涨跌
                price_diff_7 = category_info.get("price_diff_7")
                if price_diff_7 is not None:
                    trend_text = f"{price_diff_7:+.2f}%"
                    if price_diff_7 > 0:
                        parts.append(f"板块7日整体上涨{trend_text}，资金呈现净流入状态")
                    elif price_diff_7 < 0:
                        parts.append(f"板块7日整体下跌{trend_text}，资金呈现净流出状态")
                    else:
                        parts.append(f"板块7日整体持平{trend_text}，资金平稳")

                # 30日涨跌
                price_diff_30 = category_info.get("price_diff_30")
                if price_diff_30 is not None:
                    trend_text = f"{price_diff_30:+.2f}%"
                    parts.append(f"板块30日涨跌幅{trend_text}")

                # 总市值
                total_price = category_info.get("total_price")
                if total_price:
                    parts.append(f"该品类总市值：{total_price}万元")

                # 板块排名分析（可选）
                # 可以根据总市值或涨跌幅判断板块强弱
        else:
            print(f"[DEBUG] chg_type_data 不是列表")

        if len(parts) <= 1:  # 只有第一句"该饰品属于..."，说明没有获取到有效数据
            print(f"[DEBUG] 没有提取到有效品类数据")
            return f"暂无【{item_type}】板块数据"

        result = "，".join(parts) + "。"
        print(f"[DEBUG] 格式化结果: {result}")
        print(f"[DEBUG] =====================================")
        return result

    # ==================== 供需数据格式化 ====================
    @staticmethod
    def format_supply_demand_data(
        statistic_data: Optional[Dict[str, Any]],
        buff_price_data: Optional[Dict[str, Any]] = None,
        yyyp_price_data: Optional[Dict[str, Any]] = None,
        buff_sell_num_data: Optional[Dict[str, Any]] = None,
        yyyp_sell_num_data: Optional[Dict[str, Any]] = None,
        turnover_data: Optional[Dict[str, Any]] = None
    ) -> str:
        """
        格式化供需关系数据

        接口文档：statistic.md（存世量走势） + chart.md（跨平台价格 + 成交量 + 在售数量）

        Args:
            statistic_data: /api/v1/info/good/statistic 返回的库存数据
                返回: {"code": 200, "msg": "Success", "data": [{"statistic": 29346, "created_at": "2025-06-20T00:00:00"}, ...]}
            buff_price_data: Buff 平台出售价数据 (chart.md, platform=1, key=sell_price)
            yyyp_price_data: 悠悠有品平台出售价数据 (chart.md, platform=2, key=sell_price)
            buff_sell_num_data: BUFF 在售数量 (chart.md, platform=1, key=sell_num)
            yyyp_sell_num_data: 悠悠有品在售数量 (chart.md, platform=2, key=sell_num)
            turnover_data: Steam 日成交量数据 (chart.md, platform=3, key=turnover_number)

        Returns:
            自然语言描述的供需数据
        """
        print(f"\n[DEBUG] ========== DataFormatter.format_supply_demand_data ==========")
        parts = []

        # ========== 1. 库存分析 (来自 statistic.md) ==========
        if statistic_data and "data" in statistic_data:
            # API 返回的 data 直接就是数组，每个元素有 statistic 和 created_at 字段
            statistic_list = statistic_data["data"]
            print(f"[DEBUG] statistic_data 长度: {len(statistic_list) if isinstance(statistic_list, list) else 0}")

            if isinstance(statistic_list, list) and len(statistic_list) >= 2:
                # 取首尾数据计算库存变化率
                start_count = statistic_list[0].get("statistic", 0)
                end_count = statistic_list[-1].get("statistic", 0)

                if start_count > 0:
                    change_rate = ((end_count - start_count) / start_count) * 100
                    change_text = f"{change_rate:+.1f}%"
                    parts.append(f"近180天存世量从{start_count}件变至{end_count}件({change_text})")

                    # 风险预警
                    if change_rate > 15:
                        parts.append("**[风险警告]**：库存增长率超过15%，存在严重通胀风险")
                    elif change_rate < -10:
                        parts.append("库存显著减少，稀缺性增加，具备上涨潜力")
                else:
                    parts.append(f"当前存世量：{end_count}件")

        # ========== 2. 跨平台价差分析 (来自 chart.md) ==========
        buff_sell_price = None
        yyyp_sell_price = None

        # chart API 返回的 data 包含 main_data 数组（价格数据）
        if buff_price_data and "data" in buff_price_data:
            buff_data = buff_price_data["data"]
            main_data = buff_data.get("main_data", [])
            if isinstance(main_data, list) and main_data:
                # 获取最新价格（最后一个非空值）
                for price in reversed(main_data):
                    if price is not None:
                        buff_sell_price = price
                        break

        if yyyp_price_data and "data" in yyyp_price_data:
            yyyp_data = yyyp_price_data["data"]
            main_data = yyyp_data.get("main_data", [])
            if isinstance(main_data, list) and main_data:
                # 获取最新价格（最后一个非空值）
                for price in reversed(main_data):
                    if price is not None:
                        yyyp_sell_price = price
                        break

        if buff_sell_price and yyyp_sell_price:
            diff = buff_sell_price - yyyp_sell_price
            diff_rate = (diff / yyyp_sell_price) * 100 if yyyp_sell_price > 0 else 0

            if diff > 0:
                parts.append(f"当前BUFF售价(¥{buff_sell_price:.2f})比悠悠有品(¥{yyyp_sell_price:.2f})高{diff_rate:.1f}%，存在跨平台套利空间")
            elif diff < 0:
                parts.append(f"当前BUFF售价(¥{buff_sell_price:.2f})比悠悠有品(¥{yyyp_sell_price:.2f})低{abs(diff_rate):.1f}%，BUFF价格更具竞争力")
            else:
                parts.append(f"两平台价格持平，均为¥{buff_sell_price:.2f}，价差为零")

        # ========== 3. 平台供需比分析 (来自 chart.md) ==========
        buff_sell_num = None
        yyyp_sell_num = None

        if buff_sell_num_data and "data" in buff_sell_num_data:
            buff_num_data = buff_sell_num_data["data"]
            # 兼容不同的数据格式
            if isinstance(buff_num_data, dict):
                num_data = buff_num_data.get("num_data", [])
            elif isinstance(buff_num_data, list):
                num_data = buff_num_data
            else:
                num_data = []
            if isinstance(num_data, list) and num_data:
                # 获取最新数量
                for num in reversed(num_data):
                    if num is not None and isinstance(num, (int, float)):
                        buff_sell_num = int(num)
                        break

        if yyyp_sell_num_data and "data" in yyyp_sell_num_data:
            yyyp_num_data = yyyp_sell_num_data["data"]
            # 兼容不同的数据格式
            if isinstance(yyyp_num_data, dict):
                num_data = yyyp_num_data.get("num_data", [])
            elif isinstance(yyyp_num_data, list):
                num_data = yyyp_num_data
            else:
                num_data = []
            if isinstance(num_data, list) and num_data:
                # 获取最新数量
                for num in reversed(num_data):
                    if num is not None and isinstance(num, (int, float)):
                        yyyp_sell_num = int(num)
                        break

        if buff_sell_num is not None and buff_sell_num > 0:
            parts.append(f"当前BUFF在售{buff_sell_num}件")
        if yyyp_sell_num is not None and yyyp_sell_num > 0:
            parts.append(f"当前悠悠有品在售{yyyp_sell_num}件")

        if buff_sell_num is not None and yyyp_sell_num is not None and buff_sell_num > 0 and yyyp_sell_num > 0:
            ratio = buff_sell_num / yyyp_sell_num
            if ratio > 2:
                parts.append(f"BUFF在售量是悠悠有品的{ratio:.1f}倍，BUFF卖压更重")
            elif ratio < 0.5:
                parts.append(f"BUFF在售量是悠悠有品的{ratio:.1f}倍，悠悠有品卖压更重")
            else:
                parts.append(f"两平台在售量相对均衡")

        # ========== 4. 成交活跃度分析 (来自 chart.md, platform=3) ==========
        if turnover_data and "data" in turnover_data:
            turnover_result = turnover_data["data"]
            main_data = turnover_result.get("main_data", [])
            if isinstance(main_data, list) and len(main_data) >= 7:
                # 计算最近7天平均成交量
                recent_turnover = [v for v in main_data[-7:] if v is not None]
                if recent_turnover:
                    avg_turnover = sum(recent_turnover) / len(recent_turnover)
                    parts.append(f"近7日Steam平台平均日成交量约{avg_turnover:.1f}件")

                    if avg_turnover > 50:
                        parts.append("成交活跃，流动性良好")
                    elif avg_turnover < 10:
                        parts.append("成交清淡，流动性较差，可能影响变现速度")

        print(f"[DEBUG] 格式化结果: {parts}")
        print(f"[DEBUG] =====================================")

        if not parts:
            return "暂无供需数据"

        return "，".join(parts) + "。"

    # ==================== 租赁数据格式化 ====================
    # 数据来源：good.md（基础租赁信息） + chart.md（租赁趋势数据）
    @staticmethod
    def format_lease_data(lease_data: Optional[Dict[str, Any]]) -> str:
        """
        格式化租赁数据

        接口文档：good.md（基础信息） + chart.md（趋势数据）

        Args:
            lease_data: fetch_lease_data 返回的数据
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

        Returns:
            自然语言描述的租赁数据
        """
        print(f"\n[DEBUG] ========== DataFormatter.format_lease_data ==========")
        print(f"[DEBUG] lease_data: {lease_data}")

        if not lease_data:
            print(f"[DEBUG] lease_data is None or empty")
            return "暂无租赁数据"

        parts = []
        basic_data = lease_data.get("basic", {})
        trend_data = lease_data.get("trend", {})

        # ========== 1. 当前收益率 (来自 good.md) ==========
        short_lease_annual = basic_data.get("yyyp_lease_annual")
        long_lease_annual = basic_data.get("yyyp_long_lease_annual")

        if short_lease_annual is not None:
            parts.append(f"当前短租年化收益率{short_lease_annual:.2f}%")
        if long_lease_annual is not None:
            parts.append(f"当前长租年化收益率{long_lease_annual:.2f}%")

        # 收益率评级
        if long_lease_annual is not None:
            if long_lease_annual >= 6.0:
                parts.append("(高收益，租赁回报优异)")
            elif long_lease_annual >= 4.0:
                parts.append("(较高收益)")
            elif long_lease_annual >= 3.0:
                parts.append("(中等收益)")
            else:
                parts.append("(稳健型收益)")

        # ========== 2. 租赁价格 (来自 good.md) ==========
        short_lease_price = basic_data.get("yyyp_lease_price")
        long_lease_price = basic_data.get("yyyp_long_lease_price")

        if short_lease_price is not None:
            parts.append(f"当前短租日租金¥{short_lease_price:.2f}")
        if long_lease_price is not None:
            parts.append(f"当前长租日租金¥{long_lease_price:.2f}")

        # ========== 3. 过户价 (来自 good.md) ==========
        transfer_price = basic_data.get("yyyp_transfer_price")
        if transfer_price:
            parts.append(f"悠悠有品租赁过户底价：¥{transfer_price:.2f}")

        # ========== 4. 在租数量趋势 (来自 chart.md) ==========
        lease_num_history = trend_data.get("lease_num_history")
        if lease_num_history and "data" in lease_num_history:
            num_data = lease_num_history["data"].get("main_data", [])
            if isinstance(num_data, list) and len(num_data) >= 7:
                # 计算趋势
                start_list = [v for v in num_data[:7] if v is not None]
                end_list = [v for v in num_data[-7:] if v is not None]
                if start_list and end_list:
                    start_avg = sum(start_list) / len(start_list)
                    end_avg = sum(end_list) / len(end_list)

                    if end_avg > start_avg * 1.1:
                        parts.append("近90天在租数量呈上升趋势，租赁需求旺盛")
                    elif end_avg < start_avg * 0.9:
                        parts.append("近90天在租数量呈下降趋势，租赁需求减弱")
                    else:
                        parts.append("近90天在租数量相对稳定")

        # ========== 5. 收益率趋势 (来自 chart.md) ==========
        lease_annual_history = trend_data.get("lease_annual_history")
        if lease_annual_history and "data" in lease_annual_history:
            annual_data = lease_annual_history["data"].get("main_data", [])
            if isinstance(annual_data, list) and len(annual_data) >= 7:
                # 计算趋势
                start_list = [v for v in annual_data[:7] if v is not None]
                end_list = [v for v in annual_data[-7:] if v is not None]
                if start_list and end_list:
                    start_avg = sum(start_list) / len(start_list)
                    end_avg = sum(end_list) / len(end_list)

                    if end_avg > start_avg * 1.05:
                        parts.append("收益率呈上升趋势")
                    elif end_avg < start_avg * 0.95:
                        parts.append("收益率呈下降趋势，需关注市场变化")

        print(f"[DEBUG] 格式化结果: {parts}")
        print(f"[DEBUG] =====================================")

        if not parts:
            return "暂无有效租赁数据"

        return ".join(parts)".join(parts) + "。"


    # ==================== 综合格式化 ====================
    @staticmethod
    def format_all_data(
        template_id: int,
        macro_data: Optional[Dict[str, Any]] = None,
        item_info: Optional[Dict[str, Any]] = None,
        statistic_data: Optional[Dict[str, Any]] = None,
        lease_data: Optional[Dict[str, Any]] = None,
        buff_price_data: Optional[Dict[str, Any]] = None,
        yyyp_price_data: Optional[Dict[str, Any]] = None
    ) -> Dict[str, str]:
        """
        格式化所有数据

        Returns:
            {
                "macro": 宏观数据描述,
                "wear": 单品数据描述,
                "supply_demand": 供需数据描述,
                "lease": 租赁数据描述
            }
        """
        # 获取饰品类型 (从 goods_info 中获取 type_localized_name)
        item_type = ""
        if item_info and "data" in item_info:
            data = item_info["data"]
            if "goods_info" in data:
                item_type = data["goods_info"].get("type_localized_name", "未知")
            else:
                item_type = data.get("type_localized_name", data.get("type", "未知"))

        return {
            "macro": DataFormatter.format_macro_data(macro_data),
            "wear": DataFormatter.format_wear_data(item_info),
            "category": DataFormatter.format_category_data(macro_data, item_type),
            "supply_demand": DataFormatter.format_supply_demand_data(
                statistic_data, buff_price_data, yyyp_price_data
            ),
            "lease": DataFormatter.format_lease_data(lease_data)
        }


# 便捷函数
def format_data_for_analysts(template_id: int, client_data: Dict[str, Any]) -> Dict[str, str]:
    """
    从客户端数据格式化为分析师可用的数据

    Args:
        template_id: 饰品模板 ID
        client_data: CSQAQClient.fetch_all_item_data() 返回的数据

    Returns:
        格式化后的数据字典
    """
    return DataFormatter.format_all_data(
        template_id=template_id,
        macro_data=None,  # 需要单独获取
        item_info=client_data.get("info"),
        statistic_data=client_data.get("statistic"),
        lease_data=client_data.get("lease"),
        buff_price_data=client_data.get("prices", {}).get("buff"),
        yyyp_price_data=client_data.get("prices", {}).get("yyyp")
    )


if __name__ == "__main__":
    # 测试代码
    print("测试数据格式化器...")

    # 测试空数据处理
    print("\n1. 测试空数据:")
    print(DataFormatter.format_macro_data(None))
    print(DataFormatter.format_wear_data({}))

    # 测试模拟数据
    print("\n2. 测试宏观数据:")
    mock_macro = {
        "data": {
            "sub_index_data": [{"id": 1, "index_value": 2013.81, "chg_rate": -0.47}],
            "greedy_status": {"level": "high", "label": "活跃"},
            "online_number": {"current": 120, "peak": 155}
        }
    }
    print(DataFormatter.format_macro_data(mock_macro))

    print("\n3. 测试单品数据:")
    mock_item = {
        "data": {
            "name": "★ M9 Bayonet | 巨龙传说 (略有磨损)",
            "sell_price_rate_1": 0.5,
            "sell_price_rate_7": 2.3,
            "sell_price_rate_30": -12.0,
            "turnover_number": 15,
            "buff_sell_num": 89,
            "buff_buy_num": 12
        }
    }
    print(DataFormatter.format_wear_data(mock_item))

    print("\n4. 测试租赁数据:")
    mock_lease = {
        "data": {
            "short_lease_annual": 2.48,
            "long_lease_annual": 6.00,
            "lease_num": [10, 12, 15, 18, 20],
            "transfer_price": 1250
        }
    }
    print(DataFormatter.format_lease_data(mock_lease))
