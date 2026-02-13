
# 搜索联想功能实现规范 (Search Autocomplete)

## 1. 需求描述
用户在搜索框输入关键词（如 "ak 火蛇" 或 "redline"）时，系统需利用本地 JSON 数据实现**毫秒级**联想推荐，避免调用 CSQAQ API 导致延迟。

## 2. 数据源准备
- **源文件**: `shipinID.json` (包含全量 id 和 name)。
- **目标**: 应用启动时加载至内存。

## 3. 代码实现逻辑

### 第一步：安装高性能匹配库
```bash
pip install pandas rapidfuzz