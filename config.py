"""
CS-Analyst Pro 配置文件
请在此文件中填入您的 API Key
"""

# CSQAQ API Key (从 https://csqaq.com 获取)
CSQAQ_API_KEY = "CGECP1K7M7F0N3L82518X2R9"

# CSQAQ API 基础 URL
CSQAQ_BASE_URL = "https://api.csqaq.com"

# LLM API 配置 (支持 OpenAI / DeepSeek / 本地 Ollama)
LLM_API_KEY = "sk-680b448d8a6f4e889aec21f1d90c1826"
LLM_BASE_URL = "https://api.deepseek.com"  # 或 "https://api.openai.com/v1"
LLM_MODEL = "deepseek-chat"  # 或 "gpt-4o"

# 数据库配置
DB_PATH = "cs_analyst.db"

# 缓存配置 (秒)
CACHE_TTL = 3600  # 1小时 (默认 TTL)

# 缓存策略配置 (秒) - 不同数据类别使用不同的 TTL
CACHE_TTL_MACRO = 300           # 5 分钟 - 市场宏观数据
CACHE_TTL_WEAR = 1800           # 30 分钟 - 单品基础信息
CACHE_TTL_CATEGORY = 3600       # 1 小时 - 品类数据
CACHE_TTL_STATISTIC = 600       # 10 分钟 - 库存统计数据
CACHE_TTL_SUPPLY_DEMAND = 900   # 15 分钟 - 供需数据
CACHE_TTL_LEASE = 1800          # 30 分钟 - 租赁数据
CACHE_TTL_BUFF_PRICE = 300      # 5 分钟 - Buff 价格
CACHE_TTL_YYYP_PRICE = 300      # 5 分钟 - 悠悠有品价格

# 缓存清理配置
CACHE_CLEANUP_DAYS = 7          # 数据库缓存保留天数
CACHE_AUTO_CLEANUP = True       # 是否自动清理过期缓存

# 请求超时配置
REQUEST_TIMEOUT = 30
MAX_RETRIES = 3
