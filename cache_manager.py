"""
缓存管理器
实现灵活的数据缓存过期策略
"""

import time
from datetime import datetime, timedelta
from typing import Optional, Dict, Any, List
from enum import Enum
import config
import db_manager


class CacheCategory(Enum):
    """缓存类别枚举，支持不同的 TTL 策略"""
    # 市场宏观数据 - 更新频繁，缓存时间短
    MACRO = "macro"

    # 单品基础信息 - 相对稳定
    WEAR = "wear"

    # 品类数据 - 相对稳定
    CATEGORY = "category"

    # 库存统计 - 更新频繁
    STATISTIC = "statistic"

    # 供需数据 - 需要较新数据
    SUPPLY_DEMAND = "supply_demand"

    # 租赁数据 - 相对稳定
    LEASE = "lease"

    # 跨平台价格 - 实时性要求高
    BUFF_PRICE = "buff_price"
    YYYP_PRICE = "yyyp_price"

    # 供需分析 - 在售数量
    BUFF_SELL_NUM = "buff_sell_num"
    YYYP_SELL_NUM = "yyyp_sell_num"

    # 供需分析 - 求购数量
    BUFF_BUY_NUM = "buff_buy_num"
    YYYP_BUY_NUM = "yyyp_buy_num"

    # 供需分析 - Steam 成交量
    TURNOVER = "turnover"


class CachePolicy:
    """缓存策略配置"""

    # 默认 TTL 配置（秒）- 从 config.py 读取
    DEFAULT_TTLS = {
        CacheCategory.MACRO: config.CACHE_TTL_MACRO,
        CacheCategory.WEAR: config.CACHE_TTL_WEAR,
        CacheCategory.CATEGORY: config.CACHE_TTL_CATEGORY,
        CacheCategory.STATISTIC: config.CACHE_TTL_STATISTIC,
        CacheCategory.SUPPLY_DEMAND: config.CACHE_TTL_SUPPLY_DEMAND,
        CacheCategory.LEASE: config.CACHE_TTL_LEASE,
        CacheCategory.BUFF_PRICE: config.CACHE_TTL_BUFF_PRICE,
        CacheCategory.YYYP_PRICE: config.CACHE_TTL_YYYP_PRICE,
        CacheCategory.BUFF_SELL_NUM: config.CACHE_TTL_SUPPLY_DEMAND,
        CacheCategory.YYYP_SELL_NUM: config.CACHE_TTL_SUPPLY_DEMAND,
        CacheCategory.BUFF_BUY_NUM: config.CACHE_TTL_SUPPLY_DEMAND,
        CacheCategory.YYYP_BUY_NUM: config.CACHE_TTL_SUPPLY_DEMAND,
        CacheCategory.TURNOVER: config.CACHE_TTL_SUPPLY_DEMAND,
    }

    # 强制刷新时间配置（秒）- 超过此时间必须刷新
    FORCE_REFRESH_TTLS = {
        CacheCategory.MACRO: config.CACHE_TTL_MACRO * 2,
        CacheCategory.WEAR: config.CACHE_TTL_WEAR * 2,
        CacheCategory.CATEGORY: config.CACHE_TTL_CATEGORY * 2,
        CacheCategory.STATISTIC: config.CACHE_TTL_STATISTIC * 3,
        CacheCategory.SUPPLY_DEMAND: config.CACHE_TTL_SUPPLY_DEMAND * 2,
        CacheCategory.LEASE: config.CACHE_TTL_LEASE * 2,
        CacheCategory.BUFF_PRICE: config.CACHE_TTL_BUFF_PRICE * 2,
        CacheCategory.YYYP_PRICE: config.CACHE_TTL_YYYP_PRICE * 2,
        CacheCategory.BUFF_SELL_NUM: config.CACHE_TTL_SUPPLY_DEMAND * 2,
        CacheCategory.YYYP_SELL_NUM: config.CACHE_TTL_SUPPLY_DEMAND * 2,
        CacheCategory.BUFF_BUY_NUM: config.CACHE_TTL_SUPPLY_DEMAND * 2,
        CacheCategory.YYYP_BUY_NUM: config.CACHE_TTL_SUPPLY_DEMAND * 2,
        CacheCategory.TURNOVER: config.CACHE_TTL_SUPPLY_DEMAND * 2,
    }

    @classmethod
    def get_ttl(cls, category: CacheCategory) -> int:
        """获取指定类别的默认 TTL"""
        return cls.DEFAULT_TTLS.get(category, config.CACHE_TTL)

    @classmethod
    def get_force_refresh_ttl(cls, category: CacheCategory) -> int:
        """获取指定类别的强制刷新 TTL"""
        return cls.FORCE_REFRESH_TTLS.get(category, config.CACHE_TTL * 2)


class CacheEntry:
    """缓存条目"""

    def __init__(self, data: Any, ttl: int, category: str):
        self.data = data
        self.created_at = datetime.now()
        self.ttl = ttl
        self.category = category
        self.access_count = 0
        self.last_accessed = None

    def is_expired(self) -> bool:
        """检查是否过期"""
        return (datetime.now() - self.created_at).total_seconds() > self.ttl

    def needs_force_refresh(self, force_ttl: int) -> bool:
        """检查是否需要强制刷新"""
        return (datetime.now() - self.created_at).total_seconds() > force_ttl

    def get_age_seconds(self) -> float:
        """获取缓存年龄（秒）"""
        return (datetime.now() - self.created_at).total_seconds()

    def access(self):
        """记录访问"""
        self.access_count += 1
        self.last_accessed = datetime.now()

    def to_dict(self) -> Dict[str, Any]:
        """转换为字典"""
        return {
            "category": self.category,
            "created_at": self.created_at.isoformat(),
            "ttl": self.ttl,
            "age_seconds": self.get_age_seconds(),
            "is_expired": self.is_expired(),
            "access_count": self.access_count,
            "last_accessed": self.last_accessed.isoformat() if self.last_accessed else None
        }


class CacheManager:
    """缓存管理器"""

    def __init__(self, db: Optional[db_manager.DBManager] = None):
        """
        初始化缓存管理器

        Args:
            db: 数据库管理器，默认使用全局单例
        """
        self.db = db or db_manager.get_db()
        self._in_memory_cache: Dict[CacheCategory, Dict[int, CacheEntry]] = {}

    def _get_cache_key(self, template_id: int, category: CacheCategory) -> str:
        """获取缓存键"""
        return f"{category.value}:{template_id}"

    def _get_in_memory_cache(self, category: CacheCategory) -> Dict[int, CacheEntry]:
        """获取内存缓存字典"""
        if category not in self._in_memory_cache:
            self._in_memory_cache[category] = {}
        return self._in_memory_cache[category]

    def get(
        self,
        template_id: int,
        category: CacheCategory,
        allow_expired: bool = False
    ) -> Optional[Any]:
        """
        获取缓存数据

        Args:
            template_id: 饰品模板 ID
            category: 缓存类别
            allow_expired: 是否允许返回过期的缓存

        Returns:
            缓存数据，不存在或过期则返回 None
        """
        # 1. 先检查内存缓存
        memory_cache = self._get_in_memory_cache(category)
        if template_id in memory_cache:
            entry = memory_cache[template_id]
            entry.access()

            if allow_expired or not entry.is_expired():
                return entry.data
            else:
                # 过期则从内存移除
                del memory_cache[template_id]

        # 2. 检查数据库缓存
        cached = self.db.get_cached_snapshot(template_id, category.value)
        if cached:
            # 返回数据库缓存的数据
            return cached

        return None

    def set(
        self,
        template_id: int,
        category: CacheCategory,
        data: Any,
        custom_ttl: Optional[int] = None
    ):
        """
        设置缓存数据

        Args:
            template_id: 饰品模板 ID
            category: 缓存类别
            data: 要缓存的数据
            custom_ttl: 自定义 TTL（秒），默认使用策略配置
        """
        ttl = custom_ttl or CachePolicy.get_ttl(category)

        # 1. 保存到内存缓存
        memory_cache = self._get_in_memory_cache(category)
        memory_cache[template_id] = CacheEntry(data, ttl, category.value)

        # 2. 保存到数据库缓存
        self.db.save_snapshot(template_id, category.value, data)

    def invalidate(self, template_id: int, category: Optional[CacheCategory] = None):
        """
        使缓存失效

        Args:
            template_id: 饰品模板 ID
            category: 缓存类别，None 表示清除所有类别
        """
        if category:
            # 清除指定类别
            memory_cache = self._get_in_memory_cache(category)
            if template_id in memory_cache:
                del memory_cache[template_id]
        else:
            # 清除所有类别
            for cat in self._in_memory_cache.values():
                if template_id in cat:
                    del cat[template_id]

    def get_or_fetch(
        self,
        template_id: int,
        category: CacheCategory,
        fetch_func
    ) -> Any:
        """
        获取缓存或执行获取

        Args:
            template_id: 饰品模板 ID
            category: 缓存类别
            fetch_func: 数据获取函数

        Returns:
            缓存或新获取的数据
        """
        # 尝试从缓存获取
        cached = self.get(template_id, category)
        if cached is not None:
            return cached

        # 缓存未命中，调用获取函数
        data = fetch_func()
        if data is not None:
            # 保存到缓存
            self.set(template_id, category, data)

        return data

    def get_with_metadata(
        self,
        template_id: int,
        category: CacheCategory
    ) -> Optional[Dict[str, Any]]:
        """
        获取缓存数据及其元数据

        Args:
            template_id: 饰品模板 ID
            category: 缓存类别

        Returns:
            {"data": 数据, "metadata": 元数据} 或 None
        """
        # 检查内存缓存
        memory_cache = self._get_in_memory_cache(category)
        if template_id in memory_cache:
            entry = memory_cache[template_id]
            entry.access()
            return {
                "data": entry.data,
                "metadata": entry.to_dict(),
                "source": "memory"
            }

        # 检查数据库缓存
        cached = self.db.get_cached_snapshot(template_id, category.value)
        if cached:
            return {
                "data": cached,
                "metadata": {
                    "category": category.value,
                    "source": "database"
                },
                "source": "database"
            }

        return None

    def clear_memory_cache(self):
        """清空内存缓存"""
        self._in_memory_cache.clear()

    def clear_old_database_cache(self, days: int = 7):
        """
        清理旧的数据库缓存

        Args:
            days: 保留天数
        """
        self.db.clear_old_snapshots(days)

    def get_stats(self) -> Dict[str, Any]:
        """获取缓存统计信息"""
        total_entries = 0
        expired_entries = 0
        category_stats = {}

        for category, cache_dict in self._in_memory_cache.items():
            cat_expired = 0
            for entry in cache_dict.values():
                total_entries += 1
                if entry.is_expired():
                    expired_entries += 1
                    cat_expired += 1

            category_stats[category.value] = {
                "entries": len(cache_dict),
                "expired": cat_expired,
                "ttl": CachePolicy.get_ttl(category)
            }

        # 获取数据库统计
        db_stats = self.db.get_stats()

        return {
            "memory": {
                "total_entries": total_entries,
                "expired_entries": expired_entries,
                "by_category": category_stats
            },
            "database": {
                "snapshots_count": db_stats.get("snapshots_count", 0)
            }
        }

    def cleanup_expired_memory(self):
        """清理内存中的过期缓存"""
        for cache_dict in self._in_memory_cache.values():
            expired_keys = [
                tid for tid, entry in cache_dict.items()
                if entry.is_expired()
            ]
            for key in expired_keys:
                del cache_dict[key]


# 便捷的单例访问函数
_cache_manager_instance = None


def get_cache_manager() -> CacheManager:
    """获取缓存管理器单例"""
    global _cache_manager_instance
    if _cache_manager_instance is None:
        _cache_manager_instance = CacheManager()
    return _cache_manager_instance


if __name__ == "__main__":
    # 测试代码
    print("测试缓存管理器...\n")
    print("=" * 60)

    cache_mgr = CacheManager(db_manager.DBManager(":memory:"))

    # 测试基本缓存操作
    print("\n1. 测试基本缓存操作:")
    cache_mgr.set(12345, CacheCategory.MACRO, {"test": "data"})
    data = cache_mgr.get(12345, CacheCategory.MACRO)
    print(f"   获取数据: {data}")

    # 测试缓存过期
    print("\n2. 测试缓存过期策略:")
    print(f"   MACRO TTL: {CachePolicy.get_ttl(CacheCategory.MACRO)} 秒")
    print(f"   WEAR TTL: {CachePolicy.get_ttl(CacheCategory.WEAR)} 秒")
    print(f"   BUFF_PRICE TTL: {CachePolicy.get_ttl(CacheCategory.BUFF_PRICE)} 秒")

    # 测试统计
    print("\n3. 缓存统计:")
    stats = cache_mgr.get_stats()
    print(f"   内存缓存条目数: {stats['memory']['total_entries']}")
    print(f"   过期条目数: {stats['memory']['expired_entries']}")

    # 测试 get_or_fetch
    print("\n4. 测试 get_or_fetch:")
    fetch_count = [0]

    def mock_fetch():
        fetch_count[0] += 1
        return {"fetched": True, "count": fetch_count[0]}

    # 第一次调用，应该执行 fetch
    result1 = cache_mgr.get_or_fetch(99999, CacheCategory.WEAR, mock_fetch)
    print(f"   第一次调用: {result1}, fetch 被调用 {fetch_count[0]} 次")

    # 第二次调用，应该从缓存获取
    result2 = cache_mgr.get_or_fetch(99999, CacheCategory.WEAR, mock_fetch)
    print(f"   第二次调用: {result2}, fetch 被调用 {fetch_count[0]} 次")

    print("\n[OK] 所有测试完成")
