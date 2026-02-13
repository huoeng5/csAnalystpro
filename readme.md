# CS-Analyst Pro (Lite) 🚀

**基于多智能体（Multi-Agent）协作的 CS2 饰品量化投资分析工具。**

---

## 📖 项目简介

**CS-Analyst Pro** 是一款专为 CS2 饰品玩家设计的本地化投资辅助工具。通过对接 **CSQAQ** 专业数据源，利用 AI 智能体模拟真实的“投资专家团”，为饰品买入、持有、收租及抛售提供深度决策支持。

### 核心特性
- **专家会诊模式**：5 个专业分析师（大盘、单品、品类、供需、租赁）并行工作。
- **价格优先原则**：内置风控逻辑，当资产价格风险过高时，自动降低租赁收益的评价权重。
- **本地化隐私**：使用 SQLite 存储数据快照，支持本地 LLM (如 Ollama)，保障数据私密性。
- **极速响应**：具备 1 小时数据缓存机制，避免高频请求 API。

---

## 🧠 专家团构成 (The Analyst Crew)

| 分析师角色       | 核心分析维度 |
|:------------| :--- |
| **宏观市场分析师** | 市场综合指数、情绪等级（贪婪/恐惧）、全网在线人数支撑位。 |
| **单一饰品分析师** | 价格历史波动率、各平台成交量、资产流动性评分。 |
| **品类分析师**   | 饰品所属板块（匕首/印花等）的资金流向与轮动热度。 |
| **供需关系分析师** | 180 天库存存世量走势、跨平台（Buff/悠悠）价差套利空间。 |
| **租赁分析师**   | 租售比、年化回报率（长/短租）、租赁过户价稳定性。 |
| **首席总分析师**  | **决策核心**：汇总子报告，执行权重算法，产出最终评分与策略。 |

---

## 🛠️ 技术架构

- **UI 界面**: [Streamlit](，https://streamlit.io/)
- **逻辑后端**: Python 3.10+
- **数据存储**: SQLite3
- **数据来源**: [CSQAQ API](https://csqaq.com)
- **AI 大脑**: 支持 OpenAI API (GPT-4o/DeepSeek) 或本地 Ollama 调用。

---

## 🚀 快速开始

### 1. 克隆项目
```bash
git clone [https://github.com/your-username/cs-analyst-pro.git](https://github.com/your-username/cs-analyst-pro.git)
cd cs-analyst-pro

# 模块一：架构与数据协议

## 1. 系统架构
- 框架：Streamlit (UI) + Python 3.10+ (Backend)
- 模式：多智能体 (Multi-Agent) 协同分析。
- 核心流：API 取数 -> 数据清洗(Formatter) -> AI 专家会诊(Agents) -> 最终评分输出。

## 2. API 取数与清洗逻辑 (基于 CSQAQ API)
- 宏观数据：调用 /api/v1/current_data，提取指数、情绪等级(greedy_status)、在线人数。
- 单品数据：调用 /api/v1/info/good，提取各价格、涨跌幅、成交量、在售/求购数。
- 租赁数据：调用 /api/v1/lease_data，提取租金年化、过户价、在租数趋势。
- 数据转换：必须实现 Formatter 类，将原始 JSON 转换为自然语言。例如：将 "greedy_status: high" 转换为 "市场情绪：活跃"。

## 3. 后端类结构规范
- CSQAQClient: 封装所有 API 请求，处理 Headers 和 Key。
- DataFormatter: 静态类，负责 JSON 到文字模板的转换。
- DBManager: 负责 SQLite 读写与缓存检查。
- AnalystAgent: 封装 LLM 调用逻辑，支持自定义 System Prompt。

# 模块二：AI 专家团提示词架构

## 1. 核心决策逻辑：价格权重最高原则
- 判定规则：若【趋势/单品/供需分析师】提示价格存在中高风险（如破发、存世量激增），即使【租赁分析师】给出的年化回报再高，【总分析师】也必须给出“观望”或“不建议买入”的结论。

## 2. 专家角色定义 (System Prompts)
- 宏观分析师：分析市场冷热度，判断当前是“贪婪”还是“恐惧”阶段。
- 单一饰品分析师：评估价格韧性与流通性，判断单品是否属于稳健资产。
- 品类分析师：研判板块轮动，看资金是否在流入该饰品所属品类。
- 供需关系分析师：监控库存走势，通过 BUFF/悠悠有品价差发现定价异常。
- 租赁分析师：计算收益率与回本周期，判断收租潜力。
- 总分析师 (CIO)：汇总所有子报告，执行风险对冲判定，给出 0-100 综合评分。

## 3. 输出要求
- 所有的 Agent 必须支持 Markdown 格式输出。
- 总分析师需要输出：[综合评分]、[投资建议：买入/持有/观望/卖出]、[核心逻辑摘要]。

# 模块三：本地持久化与 UI 交互

## 1. SQLite 表结构
- items_index: 存储 template_id, name, last_analyzed_at。
- data_snapshots: 存储 template_id, category, raw_json, created_at。用于 1 小时内的 API 缓存。
- analysis_reports: 存储历史生成的 Markdown 报告全文、评分及建议。
- watchlist: 用户自选列表，记录 template_id 和目标价格。

## 2. 极简 UI 流程 (Streamlit 实现)
- 搜索页：文本输入框输入关键词 -> 显示饰品列表卡片。
- 详情页：显示基础价格数据 -> 点击 [深度诊断] 按钮。
- 诊断过程：展示“分析师正在会诊...”的加载动画 -> 依次渲染 5 个子报告 -> 底部高亮显示总建议和评分。

## 3. 开源与分发要求
- 数据库文件：本地生成 `cs_analyst.db`。
- 配置项：提供 `config.py` 或 `.env` 供用户填写 CSQAQ_KEY 和 LLM_API_KEY。