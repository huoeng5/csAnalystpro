"""
CS-Analyst Pro 配置文件
支持从外部 config.ini 加载用户配置
"""

import os
import sys
import configparser

def get_config_path():
    """获取外部配置文件路径"""
    if getattr(sys, 'frozen', False):
        # 打包后：配置文件在 exe 同级目录
        return os.path.join(os.path.dirname(sys.executable), "config.ini")
    else:
        # 开发环境：配置文件在项目目录
        return os.path.join(os.path.dirname(os.path.abspath(__file__)), "config.ini")

def load_config():
    """从 config.ini 加载配置"""
    config = configparser.ConfigParser()
    config_path = get_config_path()

    # 默认值
    defaults = {
        'CSQAQ_API_KEY': '',
        'CSQAQ_BASE_URL': 'https://api.csqaq.com',
        'LLM_API_KEY': '',
        'LLM_BASE_URL': 'https://api.deepseek.com',
        'LLM_MODEL': 'deepseek-chat',
    }

    print(f"[配置] 尝试读取: {config_path}")
    print(f"[配置] 文件存在: {os.path.exists(config_path)}")

    if os.path.exists(config_path):
        try:
            config.read(config_path, encoding='utf-8')
            print(f"[配置] sections: {config.sections()}")
            if 'API' in config:
                api_section = config['API']
                print(f"[配置] API section keys: {list(api_section.keys())}")
                if api_section.get('csqaq_api_key'):
                    defaults['CSQAQ_API_KEY'] = api_section.get('csqaq_api_key', '')
                if api_section.get('csqaq_base_url'):
                    defaults['CSQAQ_BASE_URL'] = api_section.get('csqaq_base_url', 'https://api.csqaq.com')
                if api_section.get('llm_api_key'):
                    defaults['LLM_API_KEY'] = api_section.get('llm_api_key', '')
                if api_section.get('llm_base_url'):
                    defaults['LLM_BASE_URL'] = api_section.get('llm_base_url', 'https://api.deepseek.com')
                if api_section.get('llm_model'):
                    defaults['LLM_MODEL'] = api_section.get('llm_model', 'deepseek-chat')
            else:
                print(f"[配置] 未找到 API section")
        except Exception as e:
            print(f"[配置] 读取 config.ini 失败: {e}")
    else:
        print(f"[配置] config.ini 不存在")

    return defaults

def save_config(csqaq_key, llm_key, llm_base_url, llm_model):
    """保存配置到 config.ini"""
    config = configparser.ConfigParser()
    config_path = get_config_path()

    config['API'] = {
        'csqaq_api_key': csqaq_key or '',
        'csqaq_base_url': 'https://api.csqaq.com',
        'llm_api_key': llm_key or '',
        'llm_base_url': llm_base_url or 'https://api.deepseek.com',
        'llm_model': llm_model or 'deepseek-chat',
    }

    with open(config_path, 'w', encoding='utf-8') as f:
        f.write("# CS-Analyst Pro 配置文件\n")
        f.write("# 请填写您的 API Key\n\n")
        config.write(f)

# 加载配置
_user_config = load_config()

# 导出的配置变量
CSQAQ_API_KEY = _user_config['CSQAQ_API_KEY']
CSQAQ_BASE_URL = _user_config['CSQAQ_BASE_URL']
LLM_API_KEY = _user_config['LLM_API_KEY']
LLM_BASE_URL = _user_config['LLM_BASE_URL']
LLM_MODEL = _user_config['LLM_MODEL']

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
