# CS-Analyst Pro API 文档

## 启动服务

```bash
python run_api.py
```

访问地址：
- 前端页面：http://localhost:8000/
- API 文档：http://localhost:8000/docs
- ReDoc 文档：http://localhost:8000/redoc

---

## API 接口列表

### 1. 健康检查

#### `GET /health`

检查服务健康状态

**响应：**
```json
{
  "status": "ok",
  "timestamp": "2024-02-12T10:00:00.000000",
  "database": {
    "items_count": 100,
    "snapshots_count": 500,
    "reports_count": 200,
    "watchlist_count": 10,
    "search_history_count": 50
  }
}
```

---

### 2. 配置接口

#### `GET /api/config`

获取 API 配置状态

**响应：**
```json
{
  "success": true,
  "data": {
    "csqaq_configured": true,
    "llm_configured": false,
    "llm_base_url": "https://api.deepseek.com",
    "llm_model": "deepseek-chat"
  }
}
```

---

### 3. 搜索接口

#### `GET /api/search/suggest`

联想查询饰品信息（自动补全）

**参数：**
| 参数 | 类型 | 必填 | 说明 |
|:-----|:-----|:-----|:-----|
| text | string | 否 | 搜索联想关键字 |

**支持的联想类型：**
- 皮肤类：二西莫夫(高达)、黑色魅影(大姐姐)、炽热之炎(火沙鹰)、巨龙传说(龙狙)等
- 武器类：SSG 08(鸟狙)、加利尔 AR(咖喱)、MAC-10(吹风机)、AWP(大狙)等
- 职业哥类：Twistzz(总监)、frozen(寒王)、electronic(电子哥)等
- 战队类：Astralis(A队)、TYLOO(天禄)、Spirit(绿龙)等
- 常规类：久经沙场(酒精)、StatTrak(暗金)、原皮/原版/无涂装等

**响应：**
```json
{
  "success": true,
  "data": [
    {
      "id": "good_id",
      "value": "饰品中文名"
    }
  ]
}
```

---

#### `GET /api/search`

搜索饰品

**参数：**
| 参数 | 类型 | 必填 | 说明 |
|:-----|:-----|:-----|:-----|
| keyword | string | 否 | 搜索关键词 |
| limit | integer | 否 | 返回数量限制 (1-100)，默认 20 |

**响应：**
```json
{
  "success": true,
  "data": {
    "items": [
      {
        "template_id": 730890,
        "name": "AK-47 | 巨龙传说 (崭新出厂)",
        "market_hash_name": "AK-47 | Dragon Lore (Factory New)",
        "icon_url": "https://example.com/icon.png",
        "last_analyzed_at": "2024-02-12T10:00:00.000000",
        "score": 85,
        "verdict": "买入",
        "last_report_at": "2024-02-12T10:00:00.000000"
      }
    ],
    "total": 1
  }
}
```

---

### 4. 饰品详情

#### `GET /api/item/{template_id}`

获取饰品信息

**路径参数：**
- `template_id`: 饰品模板 ID

**响应：**
```json
{
  "success": true,
  "data": {
    "template_id": 730890,
    "name": "AK-47 | 巨龙传说 (崭新出厂)",
    "market_hash_name": "AK-47 | Dragon Lore (Factory New)",
    "icon_url": "https://example.com/icon.png",
    "last_analyzed_at": "2024-02-12T10:00:00.000000",
    "score": 85,
    "verdict": "买入",
    "last_report_at": "2024-02-12T10:00:00.000000"
  }
}
```

---

### 5. 分析接口

#### `POST /api/analyze`

执行饰品分析

**请求体：**
```json
{
  "template_id": 730890,
  "force_refresh": false
}
```

**响应：**
```json
{
  "success": true,
  "data": {
    "template_id": 730890,
    "name": "AK-47 | 巨龙传说 (崭新出厂)",
    "overall_score": 82,
    "verdict": "买入",
    "full_markdown": "# 分析报告\n\n...",
    "created_at": "2024-02-12T10:00:00.000000",
    "from_cache": false
  }
}
```

---

### 6. 原始数据

#### `GET /api/item/{template_id}/raw-data`

获取饰品原始数据

**响应：**
```json
{
  "success": true,
  "data": {
    "template_id": 730890,
    "macro": {...},
    "info": {...},
    "statistic": {...},
    "lease": {...},
    "buff_price": {...},
    "yyyp_price": {...}
  }
}
```

---

### 7. 报告历史

#### `GET /api/item/{template_id}/report-history`

获取饰品报告历史

**参数：**
- `limit`: 返回数量限制 (1-50)，默认 10

**响应：**
```json
{
  " "success": true,
  "data": [...]
}
```

---

### 8. 自选列表

#### `GET /api/watchlist`

获取自选列表

#### `POST /api/watchlist/add`

添加到自选列表

**请求体：**
```json
{
  "template_id": 73089090,
  "target_price": null
}
```

#### `POST /api/watchlist/remove`

从自选列表移除

**请求体：**
```json
{
  "template_id": 730890
}
```

#### `GET /api/watchlist/check/{template_id}`

检查饰品是否在自选列表中

---

### 9. 搜索历史

#### `GET /api/search-history`

获取搜索历史

**参数：**
- `limit`: 返回数量限制 (1-100)，默认 20

#### `GET /api/search-history/keywords`

获取搜索关键词（用于自动补全）

---

### 10. 缓存管理

#### `GET /api/cache/stats`

获取缓存统计信息

#### `POST /api/cache/clear`

清理缓存

**请求体：**
```json
{
  "template_id": null,
  "memory_only": false
}
```

#### `POST /api/cache/cleanup`

清理过期缓存

---

### 11. 系统统计

#### `GET /api/stats`

获取系统统计信息

---

## 错误响应

所有接口在失败时返回统一格式：

```json
{
  "detail": "错误信息"
}
```

常见 HTTP 状态码：
- `200`: 成功
- `404`: 资源未找到
- `500`: 服务器内部错误
