c# Streamlit UI 使用指南

## 启动应用

### 方法一：使用启动脚本
```bash
python run_app.py
```

### 方法二：直接使用 Streamlit
```bash
streamlit run app.py
```

启动后访问：http://localhost:8501

---

## 功能说明

### 搜索页

1. **搜索框**：输入饰品名称关键词或 Template ID
   - 输入关键词：搜索数据库中的饰品
   - 输入数字：直接跳转到该 Template ID 的详情页

2. **快速访问**：预设的常用饰品 Template ID 快捷按钮

3. **搜索结果**：以卡片形式展示匹配的饰品
   - 显示饰品名称、图标、Template ID
   - 显示最新的分析评分和建议

### 详情页

详情页包含三个主要选项卡：

#### 1. 深度诊断
- **开始深度诊断**：点击后调用 5+1 专家团进行 AI 分析
- **添加收藏**：将饰品添加到自选列表
- **最终建议**：显示综合评分和投资建议
- **专家团队报告**：可展开查看各专家的分析详情
  - 宏观市场分析师
  - 单一饰品分析师
  - 品类分析师
  - 供需关系分析师
  - 租赁分析师
  - 总分析师 (决策层)
- **导出功能**：可下载 Markdown 格式的报告

#### 2. 市场数据
展示原始格式化数据：
- 宏观数据
- 单品数据
- 品类数据
- 供需数据
- 租赁数据

#### 3. 历史记录
显示该饰品的历史分析报告

### 侧边栏

#### 系统设置
- API 配置状态检查
  - CSQAQ：数据来源 API
  - LLM：AI 分析 API

#### 数据库统计
- 饰品数量
- 快照数量
- 报告数量
- 自选数量

#### 自选列表
- 显示所有收藏的饰品
- 可快速跳转到详情页
- 可移除收藏

#### 快速链接
- 清除缓存
- 清空数据库

---

## 配置要求

### config.py 配置

```python
# CSQAQ API Key (从 https://csqaq.com 获取)
CSQAQ_API_KEY = "your_api_key_here"

# LLM API 配置 (支持 OpenAI / DeepSeek / 本地 Ollama)
LLM_API_KEY = "your_llm_api_key_here"
LLM_BASE_URL = "https://api.deepseek.com"
LLM_MODEL = "deepseek-chat"
```

### 依赖安装
```bash
pip install -r requirements.txt
```

---

## 投资建议说明

| 建议 | 颜色 | 说明 |
|:-----|:-----|:-----|
| 强烈推荐 | 绿色 | 高潜力，风险低 |
| 买入 | 绿色 | 值得投资 |
| 持有 | 黄色 | 继续持有，观望 |
| 观望 | 橙色 | 不建议行动 |
| 卖出 | 红色 | 风险高，建议退出 |

---

## 故障排查

### API 连接失败
- 检查 CSQAQ_API_KEY 是否正确配置
- 检查网络连接
- 单品数据可能需要付费 API Key

### AI 分析无响应
- 检查 LLM_API_KEY 是否正确配置
- 检查 LLM_BASE_URL 和 LLM_MODEL 设置
- 尝试使用本地 Ollama：
  ```python
  LLM_BASE_URL = "http://localhost:11434/v1"
  LLM_MODEL = "qwen:14b"
  ```

### 数据库错误
- 检查 cs_analyst.db 文件权限
- 尝试删除数据库文件重新初始化

---

## 开发说明

### 项目结构
```
cs-Analyst/
├── app.py              # Streamlit 主应用
├── run_app.py          # 启动脚本
├── config.py           # 配置文件
├── csqaq_client.py     # API 客户端
├── data_formatter.py    # 数据格式化
├── db_manager.py        # 数据库管理
├── main_workflow.py     # 数据工作流
├── full_workflow.py     # 完整分析工作流
├── prompts.py          # 专家团提示词
├── analyst_agents.py    # AI 分析师代理
└── requirements.txt    # 依赖列表
```

### 扩展功能

#### 添加新的分析师
1. 在 `prompts.py` 中添加提示词
2. 在 `analyst_agents.py` 中创建分析器类
3. 在 `AnalystTeam` 中集成新分析器
4. 在 `app.py` 中添加展示 UI

#### 添加新的数据源
1. 在 `csqaq_client.py` 中添加 API 调用方法
2. 在 `data_formatter.py` 中添加格式化方法
3. 在 `main_workflow.py` 中集成到工作流
