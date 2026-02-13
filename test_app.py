# -*- coding: utf-8 -*-
"""
测试 app.py 的核心逻辑
"""

import sys
import os

# 设置输出编码为 UTF-8
if sys.platform == "win32":
    import io
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
    sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding='utf-8')

# 添加当前目录到路径
sys.path.insert(0, os.path.dirname(__file__))


# 导入核心模块
import config
import csqaq_client
import main_workflow
import full_workflow
import db_manager


def test_imports():
    """测试导入"""
    print("=" * 60)
    print("测试导入...")
    print("=" * 60)

    print(f"[OK] config: CSQAQ_API_KEY configured = {bool(config.CSQAQ_API_KEY)}")
    print(f"[OK] csqaq_client: {csqaq_client.get_client().api_key[:10]}...")
    print(f"[OK] main_workflow: {main_workflow.get_workflow().__class__.__name__}")
    print(f"[OK] full_workflow: {full_workflow.get_full_workflow().__class__.__name__}")
    print(f"[OK] db_manager: {db_manager.get_db().__class__.__name__}")


def test_database():
    """测试数据库"""
    print("\n" + "=" * 60)
    print("测试数据库...")
    print("=" * 60)

    db = db_manager.get_db()
    stats = db.get_stats()

    print(f"数据库统计:")
    for key, value in stats.items():
        print(f"  {key}: {value}")


def test_api():
    """测试 API"""
    print("\n" + "=" * 60)
    print("测试 API...")
    print("=" * 60)

    client = csqaq_client.get_client()

    # 测试获取市场数据
    print("获取市场数据...")
    macro_data = client.fetch_current_data()

    if macro_data and "data" in macro_data:
        data = macro_data["data"]
        print(f"  市场指数: {data.get('index', 0)}")
        print(f"  日涨跌幅: {data.get('index_change', 0)}%")
        print(f"  市场情绪: {data.get('greedy_status', 'unknown')}")
        print(f"  在线人数: {data.get('online_number', 0)}万")
        print("  [OK] API 连接成功")
    else:
        print("  [X] API 连接失败")


def test_item_search():
    """测试饰品搜索"""
    print("\n" + "=" * 60)
    print("测试饰品搜索...")
    print("=" * 60)

    db = db_manager.get_db()
    results = db.search_items("", limit=5)

    print(f"找到 {len(results)} 个饰品:")
    for item in results:
        name = item.get("name", "未知")
        tid = item.get("template_id")
        print(f"  - [{tid}] {name}")


def test_formatted_data():
    """测试格式化数据"""
    print("\n" + "=" * 60)
    print("测试格式化数据 (M9 巨龙 FT)...")
    print("=" * 60)

    workflow = main_workflow.get_workflow()
    template_id = 730890  # M9 巨龙 FT

    try:
        formatted_data = workflow.get_formatted_data(template_id)

        print("格式化数据:")
        for key, value in formatted_data.items():
            print(f"\n  [{key}]:")
            print(f"    {value[:100]}...")

    except Exception as e:
        print(f"[X] 错误: {e}")


if __name__ == "__main__":
    print("CS-Analyst Pro App 测试")
    print("=" * 60)

    try:
        test_imports()
        test_database()
        test_api()
        test_item_search()
        test_formatted_data()

        print("\n" + "=" * 60)
        print("[OK] 所有测试完成")
        print("=" * 60)
        print("\n运行 Streamlit 应用:")
        print("  python run_app.py")
        print("或")
        print("  streamlit run app.py")

    except Exception as e:
        print(f"\n[X] 测试失败: {e}")
        import traceback
        traceback.print_exc()
