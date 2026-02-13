# -*- coding: utf-8 -*-
"""
测试缓存管理器功能
"""

import sys
import time

# 设置输出编码为 UTF-8
if sys.platform == "win32":
    import io
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
    sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding='utf-8')

import cache_manager
import config


def test_cache_policies():
    """测试缓存策略"""
    print("=" * 60)
    print("测试缓存策略 TTL 配置")
    print("=" * 60)

    policies = [
        (cache_manager.CacheCategory.MACRO, "市场宏观数据"),
        (cache_manager.CacheCategory.WEAR, "单品基础信息"),
        (cache_manager.CacheCategory.CATEGORY, "品类数据"),
        (cache_manager.CacheCategory.STATISTIC, "库存统计"),
        (cache_manager.CacheCategory.SUPPLY_DEMAND, "供需数据"),
        (cache_manager.CacheCategory.LEASE, "租赁数据"),
        (cache_manager.CacheCategory.BUFF_PRICE, "Buff 价格"),
        (cache_manager.CacheCategory.YYYP_PRICE, "悠悠有品价格"),
    ]

    for category, name in policies:
        ttl = cache_manager.CachePolicy.get_ttl(category)
        force_ttl = cache_manager.CachePolicy.get_force_refresh_ttl(category)
        print(f"  {name:20} TTL: {ttl:4}秒  |  强制刷新 TTL: {force_ttl:4}秒")


def test_cache_basic():
    """测试基本缓存功能"""
    print("\n" + "=" * 60)
    print("测试基本缓存功能")
    print("=" * 60)

    import db_manager
    cache = cache_manager.CacheManager(db_manager.DBManager(":memory:"))

    # 写入缓存
    test_data = {"value": 42, "name": "测试数据"}
    cache.set(12345, cache_manager.CacheCategory.WEAR, test_data)

    # 读取缓存
    result = cache.get(12345, cache_manager.CacheCategory.WEAR)
    print(f"  写入数据: {test_data}")
    print(f"  读取数据: {result}")
    print(f"  结果匹配: {result == test_data}")


def test_cache_expiry():
    """测试缓存过期"""
    print("\n" + "=" * 60)
    print("测试缓存过期")
    print("=" * 60)

    import db_manager
    cache = cache_manager.CacheManager(db_manager.DBManager(":memory:"))

    # 创建一个短 TTL 的缓存条目
    cache.set(99999, cache_manager.CacheCategory.WEAR, {"test": "data"}, custom_ttl=1)

    print(f"  立即读取（未过期）: {cache.get(99999, cache_manager.CacheCategory.WEAR)}")

    time.sleep(2)  # 等待过期

    print(f"  2秒后读取（已过期）: {cache.get(99999, cache_manager.CacheCategory.WEAR)}")


def test_get_or_fetch():
    """测试 get_or_fetch 逻辑"""
    print("\n" + "=" * 60)
    print("测试 get_or_fetch (缓存命中/未命中)")
    print("=" * 60)

    import db_manager
    cache = cache_manager.CacheManager(db_manager.DBManager(":memory:"))

    fetch_count = 0

    def mock_fetch():
        nonlocal fetch_count
        fetch_count += 1
        return {"fetched": True, "count": fetch_count}

    template_id = 88888
    category = cache_manager.CacheCategory.MACRO

    # 第一次调用 - 缓存未命中，应该执行 fetch
    result1 = cache.get_or_fetch(template_id, category, mock_fetch)
    print(f"  第1次调用: fetch_count={fetch_count}, data={result1}")

    # 第二次调用 - 缓存命中，不应该执行 fetch
    result2 = cache.get_or_fetch(template_id, category, mock_fetch)
    print(f"  第2次调用: fetch_count={fetch_count}, data={result2}")

    # 使缓存失效
    cache.invalidate(template_id, category)

    # 第三次调用 - 缓存失效，应该执行 fetch
    result3 = cache.get_or_fetch(template_id, category, mock_fetch)
    print(f"  第3次调用 (失效后): fetch_count={fetch_count}, data={result3}")


def test_cache_stats():
    """测试缓存统计"""
    print("\n" + "=" * 60)
    print("测试缓存统计")
    print("=" * 60)

    import db_manager
    cache = cache_manager.CacheManager(db_manager.DBManager(":memory:"))

    # 写入多个缓存
    for i in range(5):
        cache.set(i, cache_manager.CacheCategory.WEAR, {"id": i})
    for i in range(3):
        cache.set(i, cache_manager.CacheCategory.MACRO, {"macro_id": i})

    stats = cache.get_stats()
    print(f"  内存缓存总条目数: {stats['memory']['total_entries']}")
    print(f"  过期条目数: {stats['memory']['expired_entries']}")
    print(f"  按类别统计:")
    for cat_name, cat_stats in stats['memory']['by_category'].items():
        print(f"    {cat_name}: {cat_stats['entries']} 条目, TTL={cat_stats['ttl']}秒")


def test_workflow_integration():
    """测试工作流集成"""
    print("\n" + "=" * 60)
    print("测试工作流集成")
    print("=" * 60)

    try:
        import main_workflow
        workflow = main_workflow.get_workflow()

        # 获取缓存统计
        stats = workflow.get_cache_stats()
        print(f"  工作流缓存统计: {stats}")

        # 测试缓存清理
        workflow.clear_cache(memory_only=True)
        print(f"  清理内存缓存后: {workflow.get_cache_stats()}")

    except Exception as e:
        print(f"  [X] 测试失败: {e}")


if __name__ == "__main__":
    print("CS-Analyst 缓存管理器测试")
    print("=" * 60)

    test_cache_policies()
    test_cache_basic()
    test_cache_expiry()
    test_get_or_fetch()
    test_cache_stats()
    test_workflow_integration()

    print("\n" + "=" * 60)
    print("[OK] 所有测试完成")
    print("=" * 60)
