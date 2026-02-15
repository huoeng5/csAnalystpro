# CS-Analyst Pro

基于多智能体（Multi-Agent）协作的 CS2 饰品量化投资分析工具。

## 项目简介

**CS-Analyst Pro** 是一款专为 CS2 饰品玩家设计的本地化投资辅助工具。通过对接 **CSQAQ** 专业数据源，利用 AI 智能体模拟真实的"投资专家团"，为饰品买入、持有、收租及抛售提供深度决策支持。

### 核心特性

- **专家会诊模式**：5 个专业分析师（大盘、单品、品类、供需、租赁）并行工作
- **价格优先原则**：内置风控逻辑，当资产价格风险过高时，自动降低租赁收益的评价权重
- **本地化隐私**：使用 SQLite 存储数据快照，支持本地 LLM，保障数据私密性
- **极速响应**：具备多级缓存机制，避免高频请求 API

## 专家团构成

| 分析师角色 | 核心分析维度 |
|:---|:---|
| **宏观市场分析师** | 市场综合指数、情绪等级（贪婪/恐惧）、全网在线人数支撑位 |
| **单一饰品分析师** | 价格历史波动率、各平台成交量、资产流动性评分 |
| **品类分析师** | 饰品所属板块（匕首/印花等）的资金流向与轮动热度 |
| **供需关系分析师** | 180 天库存存世量走势、跨平台（Buff/悠悠）价差套利空间 |
| **租赁分析师** | 租售比、年化回报率（长/短租）、租赁过户价稳定性 |
| **首席总分析师** | **决策核心**：汇总子报告，执行权重算法，产出最终评分与策略 |

## 技术架构

- **UI 界面**: [Streamlit](https://streamlit.io/)
- **逻辑后端**: Python 3.10+
- **数据存储**: SQLite3
- **数据来源**: [CSQAQ API](https://csqaq.com)
- **AI 大脑**: 支持 OpenAI API (GPT-4o/DeepSeek)

## 快速开始

### 1. 克隆项目

```bash
git clone https://github.com/your-username/cs-analyst-pro.git
cd cs-analyst-pro
```

### 2. 安装依赖

```bash
pip install -r requirements.txt
```

### 3. 配置 API Key

```bash
# 复制配置模板
cp config.ini.example config.ini

# 编辑 config.ini，填写您的 API Key
# - csqaq_api_key: 从 https://csqaq.com 获取
# - llm_api_key: DeepSeek 或 OpenAI API Key
```

### 4. 运行应用

```bash
# 启动后端 API 服务
python run_api.py

# 在另一个终端启动前端
python run_app.py
```

或使用启动器一键启动：

```bash
python launcher.py
```

应用将在 http://localhost:8501 打开。

## 项目结构

```
cs-analyst/
├── app.py              # Streamlit 前端主程序
├── api_server.py       # FastAPI 后端服务
├── launcher.py         # 一键启动器
├── config.py           # 配置管理
├── config.ini          # 用户配置 (需自行创建)
├── analyst_agents.py   # AI 分析师 Agent
├── prompts.py          # System Prompts
├── main_workflow.py    # 主工作流
├── full_workflow.py    # 完整分析流程
├── csqaq_client.py     # CSQAQ API 客户端
├── data_formatter.py   # 数据格式化
├── db_manager.py       # 数据库管理
├── cache_manager.py    # 缓存管理
├── build_exe.py        # 打包脚本
└── requirements.txt    # 依赖列表
```

## 打包为可执行文件

```bash
python build_exe.py
```

将在 `dist/` 目录生成可独立运行的 Windows exe 程序。

## 数据库表结构

- `items_index`: 饰品索引，存储 template_id, name, last_analyzed_at
- `data_snapshots`: 数据快照，用于 API 缓存
- `analysis_reports`: 历史分析报告
- `watchlist`: 用户自选列表

## 许可证

[MIT License](LICENSE)

## 致谢

- 数据来源: [CSQAQ](https://csqaq.com)
- AI 支持: DeepSeek / OpenAI
