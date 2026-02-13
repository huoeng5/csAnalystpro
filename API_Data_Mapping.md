# 数据源映射与清洗规范 (Data Mapping)

本文档定义了 Python 后端如何调用 CSQAQ API 并将其转换为 AI 智能体可读的自然语言格式。

---

## 1. 宏观市场分析师 (MARKET_MACRO)
**职责**：判断市场“大气候”（贪婪/恐惧），为总分析师提供仓位建议。

- **API 端点**: `/api/v1/current_data`
- **关键字段**:
  - `data.sub_index_data[id=1]`: 饰品综合指数（涨跌幅 `chg_rate`）。
  - `data.greedy_status`: 情绪状态对象 `{ "level": "high/low", "label": "活跃/恐慌" }`。
  - `data.online_number`: CS2 实时在线人数及日峰值。
- **Formatter 转换模版 (Natural Language)**:
  > "当前饰品大盘指数：2013.81，日跌幅 -0.47%，处于回调阶段。市场情绪等级：活跃 (High)。今日在线人数峰值：155万，玩家活跃度正常。"

---

## 2. 单一饰品分析师 (WEAR_ANALYST)
**职责**：评估单品价格韧性与流动性。**（风险预警核心来源）**

- **API 端点**: `/api/v1/info/`
- **关键字段**:
  - `sell_price_rate_1` / `_7` / `_30`: 1日、7日、30日价格涨跌幅。
  - `turnover_number`: 近期成交量。
  - `buff_sell_num` (在售) / `buff_buy_num` (求购): 供需比计算基础。
- **Formatter 转换模版**:
  > "该饰品 30 日涨跌幅为 +30.0%（高波动）。BUFF 平台在售 89 件，求购 12 件，供需比约为 7.4:1，卖压较重，流动性评分中等。"

---

## 3. 品类分析师 (CATEGORY_ANALYST)
**职责**：研判板块轮动（如“匕首”是否在涨），辅助判断资金流向。

- **API 端点**: `/api/v1/current_data`
- **关键字段**:
  - `data.chg_type_data`: 这是一个列表，需遍历找到当前饰品所属类型（如 type="匕首"）。
  - `price_diff_7`: 该品类 7 日整体涨跌幅。
  - `total_price`: 该品类总市值/资金量。
- **Formatter 转换模版**:
  > "该饰品属于【匕首】板块。当前匕首板块 7 日整体上涨 +2.35%，资金呈现净流入状态，板块热度高于大盘。"

---

## 4. 供需关系分析师 (SUPPLY_DEMAND)
**职责**：监控库存通胀风险与跨平台套利。**（“价格优先原则”的核心触发点）**

- **API 端点**: 
  1. `/api/v1/info/good/statistic` (获取库存)
  2. `/api/v1/info/chart` (获取跨平台价格，需分别请求 platform=1(Buff) 和 platform=2(YYYP))
- **关键字段**:
  - `statistic` (Data Range: 180天): 存世量历史数据。**重点计算期初与期末的变化率。**
  - `sell_price` (Buff vs YYYP): 计算两个平台当前最低价的差值。
- **Formatter 转换模版**:
  > "180天内存世量从 1500 件激增至 1800 件 (+20%)，**存在严重通胀风险**。当前 BUFF 售价 (¥1650) 比悠悠有品 (¥1580) 高 4.4%，套利空间微弱。"

---

## 5. 租赁分析师 (EXCHANGE_ANALYST)
**职责**：计算收租回报率。**（在价格高风险时，此报告权重将被总分析师降级）**

- **API 端点**: `/api/v1/info/chart` (请求 platform=2 悠悠有品)
- **关键字段**:
  - `short_lease_annual`: 短租年化收益率。
  - `long_lease_annual`: 长租年化收益率。
  - `lease_num`: 90天在租数量走势（判断租赁需求是否稳定）。
  - `transfer_price`: 租赁过户价（作为资产底价参考）。
- **Formatter 转换模版**:
  > "短租年化收益率 2.48%，长租年化 6.00%（高收益）。过去 90 天在租数量呈上升趋势，租赁需求旺盛。建议过户价：¥1250。"

---

## 6. 开发实施注意事项
1. **空值处理**：若 `chg_type_data` 或 `greedy_status` 为空，Formatter 必须返回 "暂无数据"，不可报错。
2. **风险对冲逻辑数据准备**：
   - Formatter 在处理 **供需数据** 时，若库存增长率 > 15%，请在文本中显式加入 **[风险警告]** 标记，以便总分析师 Agent 识别。
   - Formatter 在处理 **单品数据** 时，若 30 日跌幅 > 10%，请显式加入 **[价格下行]** 标记。