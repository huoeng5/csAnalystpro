"""
CS-Analyst Pro API 服务器
使用 FastAPI 提供 RESTful API 服务
"""

from fastapi import FastAPI, HTTPException, Query
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from pydantic import BaseModel
from typing import Optional, List, Dict, Any
from datetime import datetime
import os

import config
import main_workflow
import full_workflow
import db_manager
import cache_manager
import csqaq_client
import json
from rapidfuzz import fuzz, process
from pypinyin import lazy_pinyin, Style

# ==================== 特殊词汇映射表 ====================

# 皮肤类
SKIN_KEYWORDS = {
    "二西莫夫": "二西莫夫",
    "高达": "二西莫夫",
    "黑色魅影": "黑色魅影",
    "大姐姐": "黑色魅影",
    "炽热之炎": "炽热之炎",
    "火沙鹰": "炽热之炎",
    "巨龙传说": "巨龙传说",
    "龙狙": "巨龙传说",
    "短剑": "短剑",
    "牙签": "短剑",
    "廓尔喀刀": "廓尔喀刀",
    "尼泊尔": "廓尔喀刀",
    "穿肠刀": "穿肠刀",
    "杀猪刀": "穿肠刀",
    "外表生锈": "外表生锈",
    "破损不堪": "外表生锈",
}

# 武器类
WEAPON_KEYWORDS = {
    "AK-47": "AK-47",
    "ak47": "AK-47",
    "AK47": "AK-47",
    "ak": "AK-47",
    "M4A1-S": "M4A1-S",
    "m4a1": "M4A1-S",
    "M4A4": "M4A4",
    "m4a4": "M4A4",
    "AWP": "AWP",
    "大狙": "AWP",
    "awp": "AWP",
    "SSG 08": "SSG 08",
    "鸟狙": "SSG 08",
    "ssg08": "SSG 08",
    "加利尔 AR": "加利尔 AR",
    "咖喱": "加利尔 AR",
    "galil": "加利尔 AR",
    "MAC-10": "MAC-10",
    "吹风机": "MAC-10",
    "mac10": "MAC-10",
    "SCAR-20": "SCAR-20",
    "scar": "SCAR-20",
    "Glock-18": "Glock-18",
    "格洛克": "Glock-18",
    "glock": "Glock-18",
    "USP-S": "USP-S",
    "usp": "USP-S",
    "Desert Eagle": "Desert Eagle",
    "沙鹰": "Desert Eagle",
    "deagle": "Desert Eagle",
    "MP7": "MP7",
    "mp7": "MP7",
}

# 选手类
PLAYER_KEYWORDS = {
    "Twistzz": "Twistzz",
    "总监": "Twistzz",
    "frozen": "frozen",
    "寒王": "frozen",
    "electronic": "electronic",
    "电子哥": "electronic",
    "ZywOo": "ZywOo",
    "载物": "ZywOo",
    "大番薯": "ZywOo",
}

# 战队类
TEAM_KEYWORDS = {
    "Astralis": "Astralis",
    "A队": "Astralis",
    "TYLOO": "TYLOO",
    "天禄": "TYLOO",
    "Spirit": "Spirit",
    "绿龙": "Spirit",
    "FaZe": "FaZe",
    "黑豹": "FaZe",
    "Monte": "Monte",
    "三叉戟": "Monte",
}

# 常规类
COMMON_KEYWORDS = {
    "久经沙场": "久经沙场",
    "酒精": "久经沙场",
    "StatTrak™": "StatTrak™",
    "暗金": "StatTrak™",
    "原版": "原版",
    "原皮": "原版",
    "无涂装": "无涂装",
}

# 合并所有特殊词汇映射
SPECIAL_KEYWORDS = {**SKIN_KEYWORDS, **WEAPON_KEYWORDS, **PLAYER_KEYWORDS, **TEAM_KEYWORDS, **COMMON_KEYWORDS}


# ==================== 辅助函数 ====================

def apply_special_mapping(text):
    """应用特殊词汇映射（匹配所有可能的映射）"""
    result = text
    # 先尝试映射武器名称，优先匹配较长的名称（如 "SSG 08" 优先于 "SSG"）
    weapons_sorted = sorted(WEAPON_KEYWORDS.items(), key=lambda x: -len(x[0]))
    for alias, standard in weapons_sorted:
        if alias.lower() in result.lower():
            result = result.lower().replace(alias.lower(), standard)

    # 再映射其他特殊词汇
    for alias, standard in SPECIAL_KEYWORDS.items():
        if alias in result:
            result = result.replace(alias, standard)

    return result


def extract_keywords(text, mode="auto"):
    """
    智能提取搜索关键词

    参数:
        text: 搜索文本
        mode: 提取模式
            - "auto": 自动选择（优先 3 字符，然后 2 字符）
            - "3char": 只提取 3 字符关键词
            - "2char": 只提取 2 字符关键词
            - "mixed": 混合提取（3 字符优先，剩余用 2 字符）

    支持英文数字组合（如 "SSG 08"、"M4A4"）

    对于"蝴蝶虎牙"这样的输入：
    - mode="auto" 或 "3char": ["蝴蝶虎", "牙"]
    - mode="2char": ["蝴蝶", "虎牙"]
    """
    keywords = []
    i = 0

    while i < len(text):
        found = False

        # 提取 3 字符（仅在 auto 或 3char 模式下）
        if mode in ["auto", "mixed"] and i + 3 <= len(text):
            substr = text[i:i+3]

            # 优先提取中文字符
            if all('\u4e00' <= c <= '\u9fff' for c in substr):
                keywords.append(substr)
                i += 3
                found = True

            # 其次提取英文数字组合（如 "SSG 08"）
            elif all(c.isalnum() or c in ' |★™-' for c in substr):
                # 向前查找更多字符，组成完整词
                extended = substr
                j = i + 3
                while j < len(text) and j - i < 10:  # 最多扩展到10字符
                    if text[j] in '|★™-':
                        break
                    extended += text[j]
                    j += 1

                if len(extended) > 3:  # 至少4字符才算有效
                    keywords.append(extended)
                    i = j
                    found = True
                    break
                else:
                    i += 3
                    found = True

        # 如果没有提取到 3 字符，尝试 2 字符
        if not found and i + 2 <= len(text):
            substr = text[i:i+2]

            # 优先提取中文字符
            if all('\u4e00' <= c <= '\u9fff' for c in substr):
                keywords.append(substr)
                i += 2
                found = True

            # 其次提取英文数字组合
            elif all(c.isalnum() or c in ' |★™-' for c in substr):
                # 向前查找更多字符
                extended = substr
                j = i + 2
                while j < len(text) and j - i < 10:
                    if text[j] in '|★™-':
                        break
                    extended += text[j]
                    j += 1

                if len(extended) > 2:  # 至少3字符才算有效
                    keywords.append(extended)
                    i = j
                    found = True
                    break
                else:
                    i += 2
                    found = True

        if not found:
            i += 1

    # 特殊处理：如果有剩余未提取的中文字符，也作为 1 字符关键词
    # 检查是否有未提取的中文字符
    extracted_chars = set()
    for kw in keywords:
        extracted_chars.update(kw)

    remaining_chars = []
    for i, char in enumerate(text):
        if '\u4e00' <= char <= '\u9fff' and char not in extracted_chars:
            remaining_chars.append(char)

    # 将剩余的中文字符作为 1 字符关键词
    for char in remaining_chars:
        keywords.append(char)

    # 去重
    keywords = list(dict.fromkeys(keywords))
    return keywords


def extract_keywords_2char_only(text):
    """
    只提取 2 字符中文关键词

    对于"蝴蝶虎牙"这样的输入，返回 ["蝴蝶", "虎牙"]
    """
    keywords = []
    i = 0

    while i < len(text):
        found = False

        # 尝试提取 2 字符
        if i + 2 <= len(text):
            substr = text[i:i+2]

            # 优先提取中文字符
            if all('\u4e00' <= c <= '\u9fff' for c in substr):
                keywords.append(substr)
                i += 2
                found = True

            # 其次提取英文数字组合
            elif all(c.isalnum() or c in ' |★™-' for c in substr):
                # 向前查找更多字符
                extended = substr
                j = i + 2
                while j < len(text) and j - i < 10:
                    if text[j] in '|★™-':
                        break
                    extended += text[j]
                    j += 1

                if len(extended) > 2:  # 至少3字符才算有效
                    keywords.append(extended)
                    i = j
                    found = True
                    break
                else:
                    i += 2
                    found = True

        if not found:
            i += 1

    # 特殊处理：如果有剩余未提取的中文字符，也作为 1 字符关键词
    extracted_chars = set()
    for kw in keywords:
        extracted_chars.update(kw)

    remaining_chars = []
    for i, char in enumerate(text):
        if '\u4e00' <= char <= '\u9fff' and char not in extracted_chars:
            remaining_chars.append(char)

    # 将剩余的中文字符作为 1 字符关键词
    for char in remaining_chars:
        keywords.append(char)

    # 去重
    keywords = list(dict.fromkeys(keywords))
    return keywords


def exact_match(keywords, items):
    """
    精确匹配：物品必须包含所有关键词

    特殊处理：如果关键词中包含 2 字符词且物品中有 3 字符词包含它，则认为匹配
    如："虎" 可以匹配 "虎牙"
    """
    results = []
    for idx, item in enumerate(items):
        item_name = item.get("name", "")

        # 检查所有关键词是否都在物品名称中出现
        if all(kw in item_name for kw in keywords):
            results.append((item, 100))

        # 特殊处理：对于 2 字符关键词，检查是否可以作为 3 字符关键词的一部分
        if len(results) < 10:  # 只在没有足够精确匹配时才进行特殊处理
            for kw in keywords:
                if len(kw) == 2 and '\u4e00' <= kw[0] <= '\u9fff':
                    # 这是一个 2 字符中文词，检查是否有物品包含该词作为 3 字符词的一部分
                    for item2 in items:
                        item_name2 = item2.get("name", "")
                        if kw in item_name2 and idx != results.index(item2) if item in results else -1:
                            # 检查是否作为 3 字符词的一部分
                            # 查找包含该词的 3 字符词
                            for i in range(len(item_name2) - 2):
                                substr = item_name2[i:i+3]
                                if substr == kw:
                                    # 添加该物品并计算分数
                                    results.append((item2, 50))
                                    break
                            if len(substr) == kw:  # 如果找到 3 字符词，添加更多相关项
                                # 查找更多包含该关键词的物品
                                for item3 in items:
                                    if item3.get("name", "").find(kw) != -1:
                                        if idx != results.index(item3) if item in results else -1:
                                            results.append((item3, 40))
                                            break
                                break
                            break

    # 对精确匹配结果进行排序
    results.sort(key=lambda x: x[0].get("name", ""))
    return results


def partial_match(keywords, items):
    """
    模糊匹配：物品包含至少一个关键词

    返回: [(item, matched_count), ...]
    """
    results = []
    for idx, item in enumerate(items):
        item_name = item.get("name", "")
        # 计算匹配的关键词数量
        matched_count = sum(1 for kw in keywords if kw in item_name)
        if matched_count > 0:
            results.append((item, matched_count))

    # 按匹配关键词数量排序
    results.sort(key=lambda x: (x[1], x[0].get("name", "")), reverse=True)
    return results


def fuzzy_match(text, items, limit=50):
    """
    模糊字符串匹配：使用 RapidFuzz

    返回: [(item_name, score, index), ...]
    """
    item_names = [item.get("name", "") for item in items]
    results = process.extract(
        query=text,
        choices=item_names,
        scorer=fuzz.WRatio,
        limit=limit,
        score_cutoff=40
    )
    return results


def calculate_match_score(text, item_name, keywords):
    """
    计算匹配分数

    分数组成:
    - 30% 基础模糊匹配分 (WRatio)
    - 30% 关键词匹配分 (匹配的关键词数量 / 总关键词数量)
    - 10% 前缀匹配加分
    - 10% 特殊词汇加分
    - 20% 武器名称匹配加分
    """
    score = 0

    # 1. 基础分：模糊匹配
    base_score = fuzz.WRatio(text, item_name)
    score += base_score * 0.3

    # 2. 关键词匹配分
    if keywords:
        matched_count = sum(1 for kw in keywords if kw in item_name)
        keyword_score = (matched_count / len(keywords)) * 100
        score += keyword_score * 0.3

    # 3. 前缀匹配加分
    if item_name.startswith(text):
        score += 10

    # 4. 特殊词汇加分
    for alias in SPECIAL_KEYWORDS.keys():
        if alias in text and alias in item_name:
            score += 10
            break

    # 5. 武器名称匹配加分（新增）
    # 检查文本中是否包含武器名称，如果物品中也包含该武器，则加分
    for weapon_std in WEAPON_KEYWORDS.values():
        # 标准武器名称（如 "AK-47"）
        if weapon_std in text and weapon_std in item_name:
            score += 20
            break
        # 也检查别名（如 "ak47" -> "AK-47"）
        for alias, std in WEAPON_KEYWORDS.items():
            if alias in text and std in item_name:
                score += 20
                break
        if score >= 20:  # 如果已经加分，跳出循环
            break

    return min(score, 100)


# ==================== 加载本地饰品数据 ====================

_local_items_data = []
_local_items_with_pinyin = []

def load_local_items_data():
    """加载本地饰品数据用于快速联想，并生成拼音索引"""
    global _local_items_data, _local_items_with_pinyin
    try:
        json_path = os.path.join(os.path.dirname(__file__), "API Documentation", "shipinID.json")
        with open(json_path, 'r', encoding='utf-8') as f:
            _local_items_data = json.load(f)

        # 为每个饰品生成拼音搜索字符串
        _local_items_with_pinyin = []
        for item in _local_items_data:
            name = item.get("name", "")
            # 生成全拼和首字母
            full_pinyin = "".join(lazy_pinyin(name, style=Style.NORMAL))
            initials = "".join(lazy_pinyin(name, style=Style.FIRST_LETTER))

            # 将原始数据和拼音数据合并
            _local_items_with_pinyin.append({
                "id": item.get("id"),
                "name": name,
                "full_pinyin": full_pinyin.lower(),
                "initials": initials.lower()
            })

        print(f"[OK] Loaded {len(_local_items_data)} local items with pinyin index")
    except Exception as e:
        print(f"[WARN] Failed to load local items: {e}")
        _local_items_data = []
        _local_items_with_pinyin = []

# 启动时加载数据
load_local_items_data()


# ==================== Pydantic 模型 ====================

class SearchRequest(BaseModel):
    """搜索请求模型"""
    keyword: str
    limit: Optional[int] = 20


class AnalysisRequest(BaseModel):
    """分析请求模型"""
    template_id: int
    force_refresh: Optional[bool] = False


class WatchlistAddRequest(BaseModel):
    """添加到自选列表请求模型"""
    template_id: int
    target_price: Optional[float] = None


class WatchlistRemoveRequest(BaseModel):
    """从自选列表移除请求模型"""
    template_id: int


class ConfigUpdateRequest(BaseModel):
    """配置更新请求模型"""
    csqaq_token: Optional[str] = None
    ai_api_key: Optional[str] = None
    ai_base_url: Optional[str] = None
    ai_model: Optional[str] = None

    class Config:
        extra = "forbid"


class CacheClearRequest(BaseModel):
    """缓存清理请求模型"""
    template_id: Optional[int] = None
    memory_only: Optional[bool] = False


# ==================== API 响应模型 ====================

class BaseResponse(BaseModel):
    """基础响应模型"""
    success: bool
    message: str
    data: Optional[Any] = None


class ItemInfo(BaseModel):
    """饰品信息模型"""
    template_id: int
    name: str
    market_hash_name: Optional[str] = None
    icon_url: Optional[str] = None
    last_analyzed_at: Optional[str] = None


class SearchResult(BaseModel):
    """搜索结果模型"""
    items: List[ItemInfo]
    total: int


class ExpertReport(BaseModel):
    """专家报告模型"""
    expert_name: str
    title: str
    content: str
    score: Optional[int] = None


class AnalysisResult(BaseModel):
    """分析结果模型"""
    template_id: int
    name: str
    overall_score: Optional[int] = None
    verdict: Optional[str] = None
    expert_reports: List[ExpertReport]
    raw_data: Optional[Dict[str, Any]] = None
    created_at: str


class WatchlistItem(BaseModel):
    """自选列表项模型"""
    id: int
    template_id: int
    name: Optional[str] = None
    icon_url: Optional[str] = None
    target_price: Optional[float] = None
    added_at: str


class MemoryCacheStats(BaseModel):
    """内存缓存统计模型"""
    total_entries: int
    expired_entries: int
    by_category: Dict[str, Any]


class DatabaseCacheStats(BaseModel):
    """数据库缓存统计模型"""
    snapshots_count: int


class CacheStats(BaseModel):
    """缓存统计模型"""
    memory: MemoryCacheStats
    database: DatabaseCacheStats


class SystemStats(BaseModel):
    """系统统计模型"""
    database: Dict[str, int]
    cache: CacheStats


# ==================== FastAPI 应用 ====================

app = FastAPI(
    title="CS-Analyst Pro API",
    description="CS2 饰品投资分析 API 服务",
    version="1.0.0"
)

# 配置 CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # 生产环境应该限制域名
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 获取工作流单例
workflow = main_workflow.get_workflow()
full_analyzer = full_workflow.get_full_workflow()

# 静态文件路径
STATIC_DIR = os.path.join(os.path.dirname(__file__), "static")


# ==================== 静态文件服务 ====================

@app.get("/")
async def index():
    """返回首页 HTML"""
    index_path = os.path.join(STATIC_DIR, "index.html")
    if os.path.exists(index_path):
        return FileResponse(index_path)
    return {"message": "CS-Analyst Pro API Server", "status": "running"}


app.mount("/static", StaticFiles(directory=STATIC_DIR), name="static")


# ==================== 健康检查 ====================

@app.get("/health")
async def health_check():
    """健康检查接口"""
    try:
        db = db_manager.get_db()
        stats = db.get_stats()

        # 检查 FullAnalysisWorkflow 是否有正确的方法
        print(f"[DEBUG] full_analyzer type: {type(full_analyzer)}")
        print(f"[DEBUG] full_analyzer attributes: {dir(full_analyzer)}")

        has_analyze_method = hasattr(full_analyzer, 'analyze_by_template_id')
        has_analyze_item_method = hasattr(full_analyzer, 'analyze_item')

        print(f"[DEBUG] has analyze_by_template_id: {has_analyze_method}")
        print(f"[DEBUG] has analyze_item: {has_analyze_item_method}")

        method_name = 'analyze_by_template_id' if has_analyze_method else ('analyze_item' if has_analyze_item_method else 'MISSING')

        print(f"[DEBUG] method_name: {method_name}")

        return {
            "status": "ok",
            "timestamp": datetime.now().isoformat(),
            "database": stats,
            "workflow_method": method_name,
            "llm_configured": bool(config.LLM_API_KEY and config.LLM_API_KEY != "your_llm_api_key_here")
        }
    except Exception as e:
        print(f"[ERROR] Health check failed: {str(e)}")
        import traceback
        print(f"[ERROR] Traceback: {traceback.format_exc()}")
        raise HTTPException(status_code=500, detail=f"Health check failed: {str(e)}")


# 全局配置变量（用于动态更新）
_dynamic_csqaq_token = None
_dynamic_llm_api_key = None
_dynamic_llm_base_url = None
_dynamic_llm_model = None


def reload_config():
    """重新加载 config.py 文件"""
    global _dynamic_csqaq_token, _dynamic_llm_api_key, _dynamic_llm_base_url, _dynamic_llm_model
    import importlib
    import sys

    # 获取 api_server 模块
    api_server_module = sys.modules.get('api_server')
    if api_server_module:
        # 重新加载 config 模块
        config_module = importlib.import_module('config')
        # 更新 api_server 中的 config 引用
        importlib.reload(config_module)

        # 更新全局变量
        _dynamic_csqaq_token = config_module.CSQAQ_API_KEY
        _dynamic_llm_api_key = config_module.LLM_API_KEY
        _dynamic_llm_base_url = config_module.LLM_BASE_URL
        _dynamic_llm_model = config_module.LLM_MODEL

        print(f"[CONFIG] Config reloaded from file:")
        print(f"  - CSQAQ_API_KEY: {'***' if _dynamic_csqaq_token and _dynamic_csqaq_token != 'your_api_key_here' else '未配置'}")
        print(f"  - LLM_API_KEY: {'***' if _dynamic_llm_api_key and _dynamic_llm_api_key != 'your_llm_api_key_here' else '未配置'}")
        print(f"  - LLM_BASE_URL: {_dynamic_llm_base_url}")
        print(f"  - LLM_MODEL: {_dynamic_llm_model}")


# 应用启动时重新加载配置
reload_config()


# 测试端点 - 检查 full_analyzer 的方法
@app.get("/api/test/workflow")
async def test_workflow():
    """测试工作流方法"""
    try:
        result = {
            "full_analyzer_type": str(type(full_analyzer)),
            "methods": [m for m in dir(full_analyzer) if not m.startswith('_')],
            "has_analyze_by_template_id": hasattr(full_analyzer, 'analyze_by_template_id'),
            "has_analyze_item": hasattr(full_analyzer, 'analyze_item'),
        }
        return {"success": True, "data": result}
    except Exception as e:
        return {"success": False, "error": str(e)}


@app.get("/api/config")
async def get_api_config():
    """获取 API 配置状态"""
    return {
        "success": True,
        "data": {
            "csqaq_configured": bool(config.CSQAQ_API_KEY and config.CSQAQ_API_KEY != "your_api_key_here"),
            "llm_configured": bool(config.LLM_API_KEY and config.LLM_API_KEY != "your_llm_api_key_here"),
            "llm_base_url": config.LLM_BASE_URL,
            "llm_model": config.LLM_MODEL
        }
    }


@app.post("/api/config")
async def update_api_config(request: ConfigUpdateRequest):
    """更新 API 配置"""
    global _dynamic_csqaq_token, _dynamic_llm_api_key, _dynamic_llm_base_url, _dynamic_llm_model

    # 更新全局配置
    if request.csqaq_token:
        _dynamic_csqaq_token = request.csqaq_token
        config.CSQAQ_API_KEY = request.csqaq_token
        print("[CONFIG] Updated CSQAQ token")

    if request.ai_api_key:
        _dynamic_llm_api_key = request.ai_api_key
        config.LLM_API_KEY = request.ai_api_key
        print("[CONFIG] Updated LLM API key")

    if request.ai_base_url:
        _dynamic_llm_base_url = request.ai_base_url
        config.LLM_BASE_URL = request.ai_base_url
        print("[CONFIG] Updated LLM base URL")

    if request.ai_model:
        _dynamic_llm_model = request.ai_model
        config.LLM_MODEL = request.ai_model
        print("[CONFIG] Updated LLM model")

    # 持久化配置到 config.py 文件
    try:
        config_path = os.path.join(os.path.dirname(__file__), "config.py")
        with open(config_path, 'r', encoding='utf-8') as f:
            content = f.read()

        # 更新配置值
        if request.csqaq_token:
            content = content.replace(
                f'CSQAQ_API_KEY = "{config.CSQAQ_API_KEY}"',
                f'CSQAQ_API_KEY = "{request.csqaq_token}"'
            )
        if request.ai_api_key:
            # 直接使用正则表达式替换 LLM_API_KEY
            import re
            pattern = r'LLM_API_KEY = ".*?"'
            replacement = f'LLM_API_KEY = "{request.ai_api_key}"'
            content = re.sub(pattern, replacement, content)
        if request.ai_base_url:
            content = re.sub(
                r'LLM_BASE_URL = ".*?"',
                f'LLM_BASE_URL = "{request.ai_base_url}"',
                content
            )
        if request.ai_model:
            content = re.sub(
                r'LLM_MODEL = ".*?"',
                f'LLM_MODEL = "{request.ai_model}"',
                content
            )

        with open(config_path, 'w', encoding='utf-8') as f:
            f.write(content)

        print("[CONFIG] Configuration saved to config.py")
    except Exception as e:
        print(f"[CONFIG] Failed to save config to file: {e}")

    return {
        "success": True,
        "message": "配置已更新",
        "data": {
            "csqaq_configured": bool(config.CSQAQ_API_KEY and config.CSQAQ_API_KEY != "your_api_key_here"),
            "llm_configured": bool(config.LLM_API_KEY and config.LLM_API_KEY != "your_llm_api_key_here"),
            "llm_base_url": config.LLM_BASE_URL,
            "llm_model": config.LLM_MODEL
        }
    }


# ==================== 搜索接口 ====================

@app.get("/api/search/suggest")
async def search_suggest(
    text: str = Query("", description="搜索联想关键字")
):
    """
    联想查询饰品的ID信息

    使用多层匹配策略和智能关键词提取，支持：
    1. 精确匹配（包含所有关键词）
    2. 模糊匹配（包含部分关键词）
    3. 模糊字符串匹配（RapidFuzz）
    4. 特殊词汇映射（如"高达"→"二西莫夫"）
    5. 拼音搜索（全拼和首字母）

    支持特殊关键词联想：
    - 皮肤类：二西莫夫(高达)、黑色魅影(大姐姐)、炽热之炎(火沙鹰)、巨龙传说(龙狙)等
    - 武器类：SSG 08(鸟狙)、加利尔 AR(咖喱)、MAC-10(吹风机)、AWP(大狙)等
    - 职业哥类：Twistzz(总监)、frozen(寒王)、electronic(电子哥)等
    - 战队类：Astralis(A队)、TYLOO(天禄)、Spirit(绿龙)等

    响应格式：
    {
        "success": true,
        "data": [
            {"id": "good_id", "value": "饰品中文名", "score": 相似度分数}
        ]
    }
    """
    try:
        if not text or len(text.strip()) < 1:
            return {"success": True, "data": []}

        text = text.strip()

        # 0. 应用特殊词汇映射
        text = apply_special_mapping(text)

        # 优先使用本地数据模糊搜索
        if _local_items_with_pinyin:
            # 提取智能关键词
            keywords = extract_keywords(text)

            # 检测输入是否为拼音（只包含 ASCII 字母）
            is_pinyin_input = all((c.isalpha() and ord(c) < 128) or c.isspace() for c in text)

            # ========== 拼音搜索逻辑 ==========
            if is_pinyin_input and len(text.replace(" ", "")) >= 2:
                text_pinyin = text.replace(" ", "")

                # 1. 首先尝试精确匹配首字母
                initials_matches = []
                for i, initials in enumerate([item.get("initials", "") for item in _local_items_with_pinyin]):
                    if text_pinyin in initials:
                        initials_matches.append(i)

                if initials_matches:
                    suggestions = []
                    for idx in initials_matches[:50]:
                        item = _local_items_with_pinyin[idx]
                        suggestions.append({
                            "id": str(item.get("id")),
                            "value": item.get("name"),
                            "score": 100
                        })
                    return {"success": True, "data": suggestions}

                # 2. 尝试模糊匹配全拼
                results = process.extract(
                    query=text_pinyin,
                    choices=zip(
                        [item.get("name", "") for item in _local_items_with_pinyin],
                        [item.get("full_pinyin", "") for item in _local_items_with_pinyin]
                    ),
                    scorer=lambda x, y, score_cutoff=0: fuzz.WRatio(text_pinyin, y[1]),
                    limit=50
                )

                suggestions = []
                for (name, pinyin), score, index in results:
                    for idx, item in enumerate(_local_items_with_pinyin):
                        if item.get("name") == name:
                            suggestions.append({
                                "id": str(item.get("id")),
                                "value": item.get("name"),
                                "score": score
                            })
                            break

                if suggestions:
                    return {"success": True, "data": suggestions}

            # ========== 中文搜索逻辑 ==========
            # 多层匹配策略

            # 第一层：精确匹配（包含所有关键词）
            if keywords:
                exact_results = exact_match(keywords, _local_items_with_pinyin)

                if len(exact_results) >= 3:
                    # 精确匹配结果足够，返回前 50 个
                    suggestions = []
                    for item, score in exact_results[:50]:
                        final_score = calculate_match_score(text, item.get("name", ""), keywords)
                        suggestions.append({
                            "id": str(item.get("id")),
                            "value": item.get("name"),
                            "score": final_score
                        })
                    suggestions.sort(key=lambda x: x["score"], reverse=True)
                    return {"success": True, "data": suggestions[:50]}

                # 精确匹配结果不足，尝试 2 字符关键词
                keywords_2char = extract_keywords_2char_only(text)
                if keywords_2char != keywords:  # 只有当 2-char 关键词不同时才重试
                    exact_results_2char = exact_match(keywords_2char, _local_items_with_pinyin)

                    if len(exact_results_2char) >= 3:
                        # 2 字符关键词精确匹配结果足够
                        suggestions = []
                        for item, score in exact_results_2char[:50]:
                            final_score = calculate_match_score(text, item.get("name", ""), keywords_2char)
                            suggestions.append({
                                "id": str(item.get("id")),
                                "value": item.get("name"),
                                "score": final_score
                            })
                        suggestions.sort(key=lambda x: x["score"], reverse=True)
                        return {"success": True, "data": suggestions[:50]}

                # 第二层：模糊匹配（包含部分关键词）
                partial_results = partial_match(keywords, _local_items_with_pinyin)

                if len(partial_results) >= 10:
                    suggestions = []
                    for item, matched_count in partial_results[:50]:
                        final_score = calculate_match_score(text, item.get("name", ""), keywords)
                        suggestions.append({
                            "id": str(item.get("id")),
                            "value": item.get("name"),
                            "score": final_score
                        })
                    suggestions.sort(key=lambda x: x["score"], reverse=True)
                    return {"success": True, "data": suggestions[:50]}

                # 模糊匹配结果不足，尝试 2 字符关键词
                if keywords_2char != keywords:
                    partial_results_2char = partial_match(keywords_2char, _local_items_with_pinyin)

                    if len(partial_results_2char) >= 10:
                        suggestions = []
                        for item, matched_count in partial_results_2char[:50]:
                            final_score = calculate_match_score(text, item.get("name", ""), keywords_2char)
                            suggestions.append({
                                "id": str(item.get("id")),
                                "value": item.get("name"),
                                "score": final_score
                            })
                        suggestions.sort(key=lambda x: x["score"], reverse=True)
                        return {"success": True, "data": suggestions[:50]}

            # 第三层：模糊字符串匹配（RapidFuzz）
            item_names = [item.get("name", "") for item in _local_items_with_pinyin]
            results = process.extract(
                query=text,
                choices=item_names,
                scorer=fuzz.WRatio,
                limit=50,
                score_cutoff=40
            )

            suggestions = []
            for match_text, score, index in results:
                final_score = calculate_match_score(text, match_text, keywords if keywords else [])
                suggestions.append({
                    "id": str(_local_items_with_pinyin[index].get("id")),
                    "value": _local_items_with_pinyin[index].get("name"),
                    "score": final_score
                })

            suggestions.sort(key=lambda x: x["score"], reverse=True)

            if suggestions:
                return {"success": True, "data": suggestions[:50]}

        # 如果本地数据没有结果，尝试 CSQAQ API
        client = csqaq_client.get_client()
        result = client.fetch_search_suggest(text)

        if result and result.get("code") == 200:
            # 转换为统一格式
            suggestions = []
            for item in result.get("data", []):
                suggestions.append({
                    "id": item.get("id"),
                    "value": item.get("value"),
                    "score": 100
                })

            return {"success": True, "data": suggestions}
        else:
            # 如果 API 调用失败，返回空结果
            return {"success": True, "data": []}
    except Exception as e:
        # 出错时返回空结果，不影响用户体验
        import traceback
        print(f"[ERROR] search_suggest failed: {e}\n{traceback.format_exc()}")
        return {"success": True, "data": []}


@app.get("/api/search")
async def search_items(
    keyword: str = Query("", description="搜索关键词"),
    limit: int = Query(20, ge=1, le=100, description="返回数量限制")
):
    """搜索饰品，支持中文、拼音全拼和拼音首字母搜索"""
    try:
        if not keyword or len(keyword.strip()) < 1:
            return {"success": True, "data": {"items": [], "total": 0}}

        keyword = keyword.strip().lower()

        # 优先使用本地数据模糊搜索（数据库可能为空）
        if _local_items_with_pinyin:
            item_names = [item.get("name", "") for item in _local_items_with_pinyin]
            item_pinyins = [item.get("full_pinyin", "") for item in _local_items_with_pinyin]
            item_initials = [item.get("initials", "") for item in _local_items_with_pinyin]

            # 检测输入是否为拼音（只包含 ASCII 字母）
            is_pinyin_input = all((c.isalpha() and ord(c) < 128) or c.isspace() for c in keyword)

            matched_indices = []

            if is_pinyin_input and len(keyword.replace(" ", "")) >= 2:
                # 输入是拼音，优先匹配首字母
                keyword_pinyin = keyword.replace(" ", "")

                # 1. 精确匹配首字母
                for i, initials in enumerate(item_initials):
                    if keyword_pinyin in initials:
                        matched_indices.append(i)

                if not matched_indices:
                    # 2. 模糊匹配全拼
                    results = process.extract(
                        query=keyword_pinyin,
                        choices=item_pinyins,
                        scorer=fuzz.WRatio,
                        limit=limit,
                        score_cutoff=60
                    )
                    for _, _, idx in results:
                        if idx not in matched_indices:
                            matched_indices.append(idx)
            else:
                # 非拼音输入，使用中文模糊匹配
                results = process.extract(
                    query=keyword,
                    choices=item_names,
                    scorer=fuzz.WRatio,
                    limit=limit,
                    score_cutoff=60
                )
                for _, _, idx in results:
                    matched_indices.append(idx)

            # 构建返回结果
            items = []
            for idx in matched_indices[:limit]:
                item_data = _local_items_with_pinyin[idx]
                items.append({
                    "template_id": item_data.get("id"),
                    "name": item_data.get("name"),
                    "market_hash_name": "",
                    "icon_url": "",
                    "last_analyzed_at": None
                })

            if items:
                # 尝试从数据库获取最新报告信息
                db = db_manager.get_db()
                for item in items:
                    latest_report = db.get_latest_report(item["template_id"])
                    if latest_report:
                        item["score"] = latest_report.get("score")
                        item["verdict"] = latest_report.get("verdict")
                        item["last_report_at"] = latest_report.get("created_at")

                return {
                    "success": True,
                    "data": {
                        "items": items,
                        "total": len(items)
                    }
                }

        # 如果本地数据没有结果，尝试数据库搜索
        db = db_manager.get_db()
        results = db.search_items(keyword, limit)

        # 添加最新分析报告信息
        items_with_reports = []
        for item in results:
            template_id = item.get("template_id")
            latest_report = db.get_latest_report(template_id)

            item_with_report = {
                "template_id": template_id,
                "name": item.get("name"),
                "market_hash_name": item.get("market_hash_name"),
                "icon_url": item.get("icon_url"),
                "last_analyzed_at": item.get("last_analyzed_at")
            }

            if latest_report:
                item_with_report["score"] = latest_report.get("score")
                item_with_report["verdict"] = latest_report.get("verdict")
                item_with_report["last_report_at"] = latest_report.get("created_at")

            items_with_reports.append(item_with_report)

        return {
            "success": True,
            "data": {
                "items": items_with_reports,
                "total": len(items_with_reports)
            }
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Search failed: {str(e)}")

# ==================== 分析接口 ====================

@app.post("/api/analyze")
async def analyze_item(request: AnalysisRequest):
    """执行饰品分析"""
    try:
        # 如果需要强制刷新，先清除缓存
        if request.force_refresh:
            workflow.refresh_item_data(request.template_id)

        # 获取格式化数据
        formatted_data = workflow.get_formatted_data(request.template_id)

        # 检查是否有最新报告
        db = db_manager.get_db()
        item = db.get_item(request.template_id)
        item_name = item.get("name", "Unknown") if item else f"Item {request.template_id}"

        # 检查是否存在最新报告且未强制刷新
        if not request.force_refresh:
            latest_report = db.get_latest_report(request.template_id)
            if latest_report:
                # 从数据库获取各个分析师的报告
                analyst_reports = latest_report.get("analyst_reports", {})
                if not analyst_reports:
                    # 兼容旧数据：如果数据库中没有单独存储分析师报告，则从 full_markdown 中提取
                    analyst_reports = {
                        "macro": "",
                        "wear": "",
                        "category": "",
                        "supply_demand": "",
                        "lease": "",
                        "head": latest_report.get("full_markdown", "")
                    }

                return {
                    "success": True,
                    "data": {
                        "template_id": request.template_id,
                        "name": item_name,
                        "overall_score": latest_report.get("score"),
                        "verdict": latest_report.get("verdict"),
                        "full_markdown": latest_report.get("full_markdown"),
                        "analyst_reports": analyst_reports,
                        "created_at": latest_report.get("created_at"),
                        "from_cache": True
                    }
                }

        # 执行完整分析
        try:
            analysis_result = full_analyzer.analyze_by_template_id(request.template_id)

            return {
                "success": True,
                "data": {
                    "template_id": request.template_id,
                    "name": item_name,
                    "overall_score": analysis_result.get("score"),
                    "verdict": analysis_result.get("verdict"),
                    "full_markdown": analysis_result.get("final_report"),
                    "analyst_reports": {
                        "macro": analysis_result.get("analyst_reports", {}).get("macro", ""),
                        "wear": analysis_result.get("analyst_reports", {}).get("wear", ""),
                        "category": analysis_result.get("analyst_reports", {}).get("category", ""),
                        "supply_demand": analysis_result.get("analyst_reports", {}).get("supply_demand", ""),
                        "lease": analysis_result.get("analyst_reports", {}).get("lease", ""),
                        "head": analysis_result.get("analyst_reports", {}).get("head", "")
                    },
                    "created_at": datetime.now().replace(microsecond=0).isoformat(),
                    "from_cache": False
                }
            }
        except Exception as e:
            # 如果 AI 分析失败，返回格式化数据
            return {
                "success": True,
                "data": {
                    "template_id": request.template_id,
                    "name": item_name,
                    "overall_score": None,
                    "verdict": "AI 分析不可用",
                    "full_markdown": f"# 数据获取成功\n\n格式化数据已获取，但 AI 分析失败: {str(e)}\n\n原始数据:\n",
                    "created_at": datetime.now().replace(microsecond=0).isoformat(),
                    "from_cache": False
                }
            }

    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Analysis failed: {str(e)}")


@app.get("/api/item/{template_id}/raw-data")
async def get_item_raw_data(template_id: int):
    """获取饰品原始数据"""
    try:
        raw_data = workflow.get_raw_data(template_id)
        return {"success": True, "data": raw_data}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Get raw data failed: {str(e)}")


@app.get("/api/item/{template_id}/report-history")
async def get_report_history(template_id: int, limit: int = Query(10, ge=1, le=50)):
    """获取饰品报告历史"""
    try:
        db = db_manager.get_db()
        reports = db.get_report_history(template_id, limit)
        return {"success": True, "data": reports}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Get report history failed: {str(e)}")


@app.get("/api/item/{template_id}")
async def get_item_info(template_id: int):
    """获取饰品信息"""
    try:
        # 先从本地数据查找
        item_data = None
        for item in _local_items_with_pinyin:
            if item.get("id") == template_id:
                item_data = item
                break

        # 如果本地数据有结果，直接返回
        if item_data:
            result = {
                "template_id": item_data.get("id"),
                "name": item_data.get("name"),
                "market_hash_name": "",
                "icon_url": "",
                "last_analyzed_at": None
            }
            return {"success": True, "data": result}

        # 本地数据没有，从数据库查找
        db = db_manager.get_db()
        item = db.get_item(template_id)

        if not item:
            raise HTTPException(status_code=404, detail=f"Item {template_id} not found")

        # 获取最新分析报告
        latest_report = db.get_latest_report(template_id)

        result = {
            "template_id": item.get("template_id"),
            "name": item.get("name"),
            "market_hash_name": item.get("market_hash_name"),
            "icon_url": item.get("icon_url"),
            "last_analyzed_at": item.get("last_analyzed_at")
        }

        if latest_report:
            result["score"] = latest_report.get("score")
            result["verdict"] = latest_report.get("verdict")
            result["last_report_at"] = latest_report.get("created_at")

        return {"success": True, "data": result}
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Get item failed: {str(e)}")


# ==================== 自选列表接口 ====================

@app.get("/api/watchlist")
async def get_watchlist():
    """获取自选列表"""
    try:
        db = db_manager.get_db()
        watchlist = db.get_watchlist()
        return {"success": True, "data": watchlist}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Get watchlist failed: {str(e)}")


@app.post("/api/watchlist/add")
async def add_to_watchlist(request: WatchlistAddRequest):
    """添加到自选列表"""
    try:
        db = db_manager.get_db()
        db.add_to_watchlist(request.template_id, request.target_price)
        return {"success": True, "message": f"Item {request.template_id} added to watchlist"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Add to watchlist failed: {str(e)}")


@app.post("/api/watchlist/remove")
async def remove_from_watchlist(request: WatchlistRemoveRequest):
    """从自选列表移除"""
    try:
        db = db_manager.get_db()
        db.remove_from_watchlist(request.template_id)
        return {"success": True, "message": f"Item {request.template_id} removed from watchlist"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Remove from watchlist failed: {str(e)}")


@app.get("/api/watchlist/check/{template_id}")
async def check_in_watchlist(template_id: int):
    """检查饰品是否在自选列表中"""
    try:
        db = db_manager.get_db()
        in_watchlist = db.is_in_watchlist(template_id)
        return {"success": True, "data": {"in_watchlist": in_watchlist}}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Check watchlist failed: {str(e)}")


# ==================== 搜索历史接口 ====================

@app.get("/api/search-history")
async def get_search_history(limit: int = Query(20, ge=1, le=100)):
    """获取搜索历史"""
    try:
        db = db_manager.get_db()
        history = db.get_search_history(limit)
        return {"success": True, "data": history}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Get search history failed: {str(e)}")


@app.get("/api/search-history/keywords")
async def get_search_keywords(limit: int = Query(20, ge=1, le=100)):
    """获取搜索关键词（用于自动补全）"""
    try:
        db = db_manager.get_db()
        keywords = db.get_unique_search_keywords(limit)
        return {"success": True, "data": keywords}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Get search keywords failed: {str(e)}")


# ==================== 缓存管理接口 ====================

@app.get("/api/cache/stats")
async def get_cache_stats():
    """获取缓存统计信息"""
    try:
        stats = workflow.get_cache_stats()
        return {"success": True, "data": stats}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Get cache stats failed: {str(e)}")


@app.post("/api/cache/clear")
async def clear_cache(request: CacheClearRequest):
    """清理缓存"""
    try:
        workflow.clear_cache(request.template_id, request.memory_only)
        return {
            "success": True,
            "message": f"Cache cleared for template_id={request.template_id}, memory_only={request.memory_only}"
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Clear cache failed: {str(e)}")


@app.post("/api/cache/cleanup")
async def cleanup_cache():
    """清理过期缓存"""
    try:
        cache_mgr = cache_manager.get_cache_manager()
        cache_mgr.cleanup_expired_memory()
        cache_mgr.clear_old_database_cache(days=7)
        return {"success": True, "message": "Expired cache cleaned up"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Cleanup cache failed: {str(e)}")


# ==================== 系统统计接口 ====================

@app.get("/api/stats")
async def get_system_stats():
    """获取系统统计信息"""
    try:
        db = db_manager.get_db()
        db_stats = db.get_stats()
        cache_stats = workflow.get_cache_stats()

        return {
            "success": True,
            "data": {
                "database": db_stats,
                "cache": cache_stats
            }
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Get system stats failed: {str(e)}")


# ==================== 启动脚本 ====================

if __name__ == "__main__":
    import uvicorn

    print("=" * 60)
    print("CS-Analyst Pro API Server")
    print("=" * 60)
    print(f"访问地址: http://localhost:8000")
    print(f"API 文档: http://localhost:8000/docs")
    print(f"前端页面: http://localhost:8000/")
    print("=" * 60)

    uvicorn.run(
        "api_server:app",
        host="0.0.0.0",
        port=8000,
        reload=True
    )
