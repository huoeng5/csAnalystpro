-- 饰品基础索引表
CREATE TABLE IF NOT EXISTS items_index (
    template_id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    market_hash_name TEXT,
    icon_url TEXT,
    last_analyzed_at DATETIME
);

-- API 数据快照表 (用于 1 小时缓存)
CREATE TABLE IF NOT EXISTS data_snapshots (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    template_id INTEGER,
    category TEXT, -- 'macro', 'lease', 'supply', 'wear'
    raw_json TEXT, -- API 返回的原始数据
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP
);

-- 分析报告历史表
CREATE TABLE IF NOT EXISTS analysis_reports (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    template_id INTEGER,
    score INTEGER,
    verdict TEXT, -- '买入', '观望' 等
    full_markdown TEXT, -- 最终生成的完整报告
    formatted_market_data_json TEXT, -- 格式化市场数据 (JSON)
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP
);