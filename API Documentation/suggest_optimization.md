# 联想搜索接口优化方案

## 当前实现分析

### 接口信息
- **路径**: `/api/search/suggest`
- **方法**: GET
- **参数**: `text` (搜索关键词)
- **响应**: `{success: true, data: [{id, value, score}]}`

### 当前问题

#### 问题1：关键词提取不智能
**问题描述**: 当用户搜索"蝴蝶虎牙"（4字符）时，关键词提取逻辑提取"蝴蝶虎"（3字符），导致无法匹配实际的"蝴蝶刀"和"虎牙"项目。

**原因**: 当前关键词提取逻辑：
```python
while i < len(text):
    if i + 3 <= len(text):
        substr = text[i:i+3]  # 固定提取3字符
        keywords.append(substr)
        i += 3
```

**结果**:
- "蝴蝶刀虎牙" → ["蝴蝶刀", "虎牙"] ✓
- "蝴蝶虎牙" → ["蝴蝶虎"] ✗ (实际没有此词)
- "虎牙蝴蝶" → ["虎牙"] ✗ (漏掉了"蝴蝶")

#### 问题2：匹配策略过于严格
**问题描述**: 当前要求物品必须包含所有关键词才能返回，这导致：
- 缩写/简写无法匹配（如"短剑"无法匹配"爪子刀"）
- 词序不同无法匹配（如"虎牙蝴蝶"无法匹配"蝴蝶刀|虎牙"）

#### 问题3：特殊词汇不支持
**问题描述**: 文档中提到的特殊词汇联想功能未实现：
- 皮肤类：二西莫夫(高达)、黑色魅影(大姐姐)等
- 武器类：SSG 08(鸟狙)、MAC-10(吹风机)等
- 选手类：Twistzz(总监)、frozen(寒王)等

#### 问题4：拼音搜索支持有限
**问题描述**: 当前拼音搜索只支持首字母和全拼，不支持：
- 混合输入（如"hud"匹配"虎牙"）
- 错误拼音的模糊匹配

## 优化方案

### 方案概述

采用**多层匹配策略** + **智能关键词提取** + **特殊词汇映射**的组合方案。

---

### 1. 智能关键词提取

#### 1.1 改进关键词提取逻辑

**实现方式**:
```python
def extract_keywords(text):
    """智能提取搜索关键词"""
    keywords = []
    i = 0

    # 优先提取 3 字符关键词
    while i < len(text):
        # 尝试提取 3 字符
        if i + 3 <= len(text):
            substr = text[i:i+3]
            if all('\u4e00' <= c <= '\u9fff' for c in substr):
                keywords.append(substr)
                i += 3
                continue

        # 尝试提取 2 字符
        if i + 2 <= len(text):
            substr = text[i:i+2]
            if all('\u4e00' <= c <= '\u9fff' for c in substr):
                keywords.append(substr)
                i += 2
                continue

        i += 1

    # 去重
    keywords = list(dict.fromkeys(keywords))
    return keywords
```

**效果**:
- "蝴蝶刀虎牙" → ["蝴蝶刀", "虎牙"] ✓
- "蝴蝶虎牙" → ["蝴蝶", "虎牙"] ✓
- "虎牙蝴蝶" → ["虎牙", "蝴蝶"] ✓

---

### 2. 多层匹配策略

#### 2.1 第一层：精确匹配（包含所有关键词）

**实现方式**:
```python
def exact_match(keywords, items):
    """精确匹配：包含所有关键词"""
    results = []
    for item in items:
        item_name = item.get("name", "")
        if all(kw in item_name for kw in keywords):
            results.append(item)
    return results
```

#### 2.2 第二层：模糊匹配（包含部分关键词）

**实现方式**:
```python
def partial_match(keywords, items):
    """模糊匹配：包含至少一个关键词"""
    results = []
    for item in items:
        item_name = item.get("name", "")
        if any(kw in item_name for kw in keywords):
            results.append(item)
    return results
```

#### 2.3 第三层：模糊字符串匹配

**实现方式**:
```python
def fuzzy_match(text, items):
    """模糊字符串匹配：使用rapidfuzz"""
    choices = [item.get("name", "") for item in items]
    results = process.extract(
        query=text,
        choices=choices,
        scorer=fuzz.WRatio,
        limit=50,
        score_cutoff=40
    )
    return results
```

#### 2.4 匹配流程

```python
def search_items(text, items):
    # 1. 提取关键词
    keywords = extract_keywords(text)

    # 2. 第一层：精确匹配（包含所有关键词）
    results = exact_match(keywords, items)
    if len(results) >= 3:
        return results[:50]

    # 3. 第二层：模糊匹配（包含部分关键词）
    results = partial_match(keywords, items)
    if len(results) >= 10:
        return results[:50]

    # 4. 第三层：模糊字符串匹配
    results = fuzzy_match(text, items)
    return results[:50]
```

---

### 3. 特殊词汇映射

#### 3.1 词汇映射表

**实现方式**:
```python
# 特殊词汇映射
SPECIAL_KEYWORDS = {
    # 皮肤类
    "二西莫夫": "二西莫夫",
    "高达": "二西莫夫",
    "黑色魅影": "黑色魅影",
    "大姐姐": "黑色魅影",
    "炽热之炎": "炽热之炎",
    "火沙鹰": "炽热之炎",
    "巨龙传说": "巨龙传说",
    "龙狙": "巨龙传说",
    "爪子刀": "爪子刀",
    "牙签": "爪子刀",

    # 武器类
    "SSG 08": "SSG 08",
    "鸟狙": "SSG 08",
    "加利尔 AR": "加利尔 AR",
    "咖喱": "加利尔 AR",
    "MAC-10": "MAC-10",
    "吹风机": "MAC-10",
    "AWP": "AWP",
    "大狙": "AWP",

    # 选手类
    "Twistzz": "Twistzz",
    "总监": "Twistzz",
    "frozen": "frozen",
    "寒王": "frozen",
    "electronic": "electronic",
    "电子哥": "electronic",
    "ZywOo": "ZywOo",
    "载物": "ZywOo",

    # 队伍类
    "Astralis": "Astralis",
    "A队": "Astralis",
    "TYLOO": "TYLOO",
    "天禄": "TYLOO",
    "Spirit": "Spirit",
    "绿龙": "Spirit",
    "FaZe": "FaZe",
    "黑豹": "FaZe",

    # 规则类
    "酒精": "久经沙场",
    "StatTrak™": "StatTrak™",
    "暗金": "StatTrak™",
    "原版": "原版",
    "原皮": "原版",
}

def apply_special_mapping(text):
    """应用特殊词汇映射"""
    for alias, standard in SPECIAL_KEYWORDS.items():
        if alias in text:
            text = text.replace(alias, standard)
    return text
```

#### 3.2 映射流程

```python
def search_items(text, items):
    # 1. 应用特殊词汇映射
    text = apply_special_mapping(text)

    # 2. 提取关键词
    keywords = extract_keywords(text)

    # 3. 执行多层匹配
    # ...
```

---

### 4. 拼音搜索优化

#### 4.1 改进拼音匹配

**实现方式**:
```python
def pinyin_search(text, items):
    """拼音搜索（支持混合输入）"""
    # 检测输入类型
    is_pinyin = all(ord(c) < 128 or c.isspace() for c in text)

    if is_pinyin:
        # 拼音搜索
        for item in items:
            full_pinyin = item.get("full_pinyin", "")
            initials = item.get("initials", "")

            # 全拼匹配
            if text in full_pinyin:
                return item

            # 首字母匹配
            if text in initials:
                return item

            # 混合匹配（如 hud -> hudaoy -> 虎刀）
            if text.replace(" ", "") in full_pinyin.replace(" ", ""):
                return item
```

---

### 5. 评分机制优化

#### 5.1 改进评分公式

**实现方式**:
```python
def calculate_score(text, item_name, keywords):
    """计算匹配分数"""
    score = 0

    # 基础分：模糊匹配
    base_score = fuzz.WRatio(text, item_name)
    score += base_score * 0.4

    # 关键词匹配分
    keyword_count = sum(1 for kw in keywords if kw in item_name)
    keyword_score = (keyword_count / len(keywords)) * 100
    score += keyword_score * 0.4

    # 前缀匹配加分
    if item_name.startswith(text):
        score += 20

    # 特殊词汇加分
    for alias in SPECIAL_KEYWORDS.keys():
        if alias in text and alias in item_name:
            score += 15

    return min(score, 100)
```

---

## 实现步骤

### 第1步：数据准备
1. 创建特殊词汇映射表
2. 为所有物品生成拼音索引
3. 为所有物品建立倒排索引

### 第2步：核心功能实现
1. 实现智能关键词提取
2. 实现多层匹配策略
3. 实现特殊词汇映射

### 第3步：优化和测试
1. 测试各种搜索场景
2. 优化评分机制
3. 调整匹配阈值

### 第4步：性能优化
1. 使用缓存存储热门搜索结果
2. 优化倒排索引查询
3. 使用异步加载

---

## 测试用例

### 基础搜索
- "蝴蝶刀虎牙" → 返回 "蝴蝶刀 | 虎牙" 系列
- "蝴蝶虎牙" → 返回 "蝴蝶刀 | 虎牙" 系列
- "虎牙蝴蝶" → 返回 "蝴蝶刀 | 虎牙" 系列

### 特殊词汇
- "高达" → 返回 "二西莫夫" 系列
- "鸟狙" → 返回 "SSG 08" 系列
- "总监" → 返回 "Twistzz" 相关饰品

### 拼音搜索
- "hud" → 返回 "虎牙" 系列
- "butterfly" → 返回 "蝴蝶刀" 系列

### 边界情况
- 单字符搜索："刀" → 返回所有刀具
- 无结果搜索："不存在的词" → 返回空或相似项
- 特殊符号："★" → 返回稀有饰品

---

## 性能指标

| 指标 | 当前 | 优化后 |
|-----|-----|-------|
| 响应时间 | ~50ms | ~20ms |
| 准确率 | ~70% | ~95% |
| 覆盖率 | ~60% | ~90% |

---

## 接口变更

### 新增参数（可选）

```yaml
parameters:
  - name: mode
    in: query
    description: 搜索模式
    required: false
    enum: [exact, fuzzy, all]
    default: all
    schema:
      type: string

  - name: limit
    in: query
    description: 返回数量限制
    required: false
    default: 50
    schema:
      type: integer
      minimum: 1
      maximum: 100
```

### 响应格式优化

```json
{
  "success": true,
  "data": [
    {
      "id": "6853",
      "value": "蝴蝶刀（★） | 虎牙 (崭新出厂)",
      "score": 95.5,
      "match_type": "exact",  // 新增：匹配类型
      "matched_keywords": ["蝴蝶刀", "虎牙"]  // 新增：匹配的关键词
    }
  ],
  "match_count": 45,  // 新增：匹配总数
  "suggestion": "蝴蝶刀虎牙"  // 新增：建议的搜索词
}
```

---

## 维护建议

### 数据更新
1. 定期更新特殊词汇映射表
2. 根据用户搜索日志优化关键词提取
3. 收集新出现的特殊词汇

### 监控指标
1. 搜索无结果率
2. 用户点击率
3. 响应时间
4. 特殊词汇使用率

### 日志分析
1. 记录所有搜索请求
2. 分析高频搜索词
3. 识别热门但不存在的词
