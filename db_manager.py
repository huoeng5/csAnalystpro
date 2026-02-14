"""
数据库管理器
负责 SQLite 数据库的读写、缓存检查与持久化
"""

import sqlite3
import json
from datetime import datetime, timedelta
from typing import Optional, Dict, Any, List
import os
import config


class DBManager:
    """SQLite 数据库管理器"""

    def __init__(self, db_path: str = None):
        """
        初始化数据库管理器

        Args:
            db_path: 数据库文件路径，默认从 config 读取
        """
        self.db_path = db_path or config.DB_PATH
        self.cache_ttl = config.CACHE_TTL
        self._init_db()

    def _get_connection(self) -> sqlite3.Connection:
        """获取数据库连接"""
        # 如果是内存数据库且已存在长期连接，返回该连接
        if self.db_path == ":memory:" and hasattr(self, '_long_conn') and self._long_conn:
            return self._long_conn

        conn = sqlite3.connect(self.db_path)
        conn.row_factory = sqlite3.Row  # 返回字典格式
        return conn

    def _init_db(self):
        """初始化数据库表结构"""
        # 保持一个长期连接用于内存数据库
        if self.db_path == ":memory:":
            self._long_conn = self._get_connection()
            conn = self._long_conn
        else:
            conn = self._get_connection()

        cursor = conn.cursor()

        # 饰品基础索引表
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS items_index (
                template_id INTEGER PRIMARY KEY,
                name TEXT NOT NULL,
                market_hash_name TEXT,
                icon_url TEXT,
                last_analyzed_at DATETIME
            )
        """)

        # API 数据快照表 (用于 1 小时缓存)
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS data_snapshots (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                template_id INTEGER,
                category TEXT,
                raw_json TEXT,
                created_at DATETIME DEFAULT CURRENT_TIMESTAMP
            )
        """)

        # 分析报告历史表
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS analysis_reports (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                template_id INTEGER,
                score INTEGER,
                verdict TEXT,
                full_markdown TEXT,
                analyst_reports_json TEXT,
                created_at DATETIME DEFAULT CURRENT_TIMESTAMP
            )
        """)

        # 迁移：为现有数据库添加 analyst_reports_json 列（如果不存在）
        try:
            cursor.execute("ALTER TABLE analysis_reports ADD COLUMN analyst_reports_json TEXT")
        except sqlite3.OperationalError:
            # 列已存在，忽略错误
            pass

        # 迁移：为现有数据库添加 item_name 列（如果不存在）
        try:
            cursor.execute("ALTER TABLE analysis_reports ADD COLUMN item_name TEXT")
        except sqlite3.OperationalError:
            # 列已存在，忽略错误
            pass

        #用户自选表
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS watchlist (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                template_id INTEGER NOT NULL,
                target_price REAL,
                added_at DATETIME DEFAULT CURRENT_TIMESTAMP,
                UNIQUE(template_id)
            )
        """)

        # 搜索历史表
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS search_history (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                keyword TEXT NOT NULL,
                template_id INTEGER,
                searched_at DATETIME DEFAULT CURRENT_TIMESTAMP
            )
        """)

        # 创建索引
        cursor.execute("""
            CREATE INDEX IF NOT EXISTS idx_snapshots_template_category
            ON data_snapshots(template_id, category)
        """)

        cursor.execute("""
            CREATE INDEX IF NOT EXISTS idx_snapshots_created
            ON data_snapshots(created_at)
        """)

        cursor.execute("""
            CREATE INDEX IF NOT EXISTS idx_reports_template
            ON analysis_reports(template_id)
        """)

        cursor.execute("""
            CREATE INDEX IF NOT EXISTS idx_search_history_keyword
            ON search_history(keyword)
        """)

        cursor.execute("""
            CREATE INDEX IF NOT EXISTS idx_search_history_searched_at
            ON search_history(searched_at DESC)
        """)

        conn.commit()

    # ==================== 饰品索引管理 ====================
    def upsert_item(self, template_id: int, name: str, market_hash_name: str = None, icon_url: str = None):
        """
        插入饰品索引（仅当记录不存在时插入，不覆盖已有记录）

        Args:
            template_id: 饰品模板 ID
            name: 饰品名称
            market_hash_name: 市场哈希名称
            icon_url: 图标 URL
        """
        with self._get_connection() as conn:
            cursor = conn.cursor()
            # 使用 INSERT OR IGNORE 只在记录不存在时插入，避免覆盖已有数据
            cursor.execute("""
                INSERT OR IGNORE INTO items_index
                (template_id, name, market_hash_name, icon_url, last_analyzed_at)
                VALUES (?, ?, ?, ?, ?)
            """, (template_id, name, market_hash_name, icon_url, None))
            conn.commit()

    def get_item(self, template_id: int) -> Optional[Dict[str, Any]]:
        """
        获取饰品信息

        Args:
            template_id: 饰品模板 ID

        Returns:
            饰品信息字典，不存在返回 None
        """
        with self._get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(
                "SELECT * FROM items_index WHERE template_id = ?",
                (template_id,)
            )
            row = cursor.fetchone()
            return dict(row) if row else None

    def search_items(self, keyword: str, limit: int = 20) -> List[Dict[str, Any]]:
        """
        搜索饰品

        Args:
            keyword: 搜索关键词
            limit: 返回结果数量限制

        Returns:
            匹配的饰品列表
        """
        with self._get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("""
                SELECT * FROM items_index
                WHERE name LIKE ?
                ORDER BY last_analyzed_at DESC NULLS LAST
                LIMIT ?
            """, (f"%{keyword}%", limit))
            return [dict(row) for row in cursor.fetchall()]

    def update_analyzed_time(self, template_id: int):
        """
        更新饰品最后分析时间

        Args:
            template_id: 饰品模板 ID
        """
        with self._get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("""
                UPDATE items_index
                SET last_analyzed_at = ?
                WHERE template_id = ?
            """, (datetime.now().isoformat(), template_id))
            conn.commit()

    # ==================== 数据快照缓存管理 ====================
    def save_snapshot(self, template_id: int, category: str, data: Dict[str, Any]):
        """
        保存数据快照

        Args:
            template_id: 饰品模板 ID
            category: 数据类别 ('macro', 'lease', 'supply', 'wear')
            data: 要缓存的数据
        """
        with self._get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("""
                INSERT INTO data_snapshots (template_id, category, raw_json)
                VALUES (?, ?, ?)
            """, (template_id, category, json.dumps(data, ensure_ascii=False)))
            conn.commit()

    def get_cached_snapshot(self, template_id: int, category: str) -> Optional[Dict[str, Any]]:
        """
        获取缓存的数据快照（未过期）

        Args:
            template_id: 饰品模板 ID
            category: 数据类别

        Returns:
            缓存的数据，未命中或已过期返回 None
        """
        expiry_time = datetime.now() - timedelta(seconds=self.cache_ttl)

        with self._get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("""
                SELECT raw_json FROM data_snapshots
                WHERE template_id = ? AND category = ? AND created_at > ?
                ORDER BY created_at DESC
                LIMIT 1
            """, (template_id, category, expiry_time.isoformat()))

            row = cursor.fetchone()
            if row:
                return json.loads(row["raw_json"])
            return None

    def clear_old_snapshots(self, days: int = 7):
        """
        清理过期的数据快照

        Args:
            days: 保留天数
        """
        expiry_time = datetime.now() - timedelta(days=days)

        with self._get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("""
                DELETE FROM data_snapshots
                WHERE created_at < ?
            """, (expiry_time.isoformat(),))
            conn.commit()

    # ==================== 分析报告管理 ====================
    def save_report(
        self,
        template_id: int,
        score: int,
        verdict: str,
        full_markdown: str,
        analyst_reports: Dict[str, str] = None,
        item_name: str = None,
        formatted_market_data: Dict[str, str] = None
    ):
        """
        保存分析报告

        Args:
            template_id: 饰品模板 ID
            score: 综合评分 (0-100)
            verdict: 投资建议
            full_markdown: 完整报告 Markdown
            analyst_reports: 各分析师报告字典 (可选)
            item_name: 饰品名称 (可选，用于历史记录显示)
            formatted_market_data: 格式化市场数据 (可选)
        """
        with self._get_connection() as conn:
            cursor = conn.cursor()

            # 确保表有 formatted_market_data_json 列
            cursor.execute("PRAGMA table_info(analysis_reports)")
            columns = {col[1] for col in cursor.fetchall()}
            if 'formatted_market_data_json' not in columns:
                cursor.execute("ALTER TABLE analysis_reports ADD COLUMN formatted_market_data_json TEXT")

            analyst_reports_json = json.dumps(analyst_reports, ensure_ascii=False) if analyst_reports else None
            market_data_json = json.dumps(formatted_market_data, ensure_ascii=False) if formatted_market_data else None

            cursor.execute("""
                INSERT INTO analysis_reports
                (template_id, score, verdict, full_markdown, analyst_reports_json, item_name, formatted_market_data_json)
                VALUES (?, ?, ?, ?, ?, ?, ?)
            """, (template_id, score, verdict, full_markdown, analyst_reports_json, item_name, market_data_json))
            conn.commit()

    def get_latest_report(self, template_id: int) -> Optional[Dict[str, Any]]:
        """
        获取饰品最新的分析报告

        Args:
            template_id: 饰品模板 ID

        Returns:
            报告字典，不存在返回 None
        """
        with self._get_connection() as conn:
            cursor = conn.cursor()
            # 检查列是否存在（用于向后兼容）
            cursor.execute("PRAGMA table_info(analysis_reports)")
            columns = {col[1] for col in cursor.fetchall()}

            cursor.execute("""
                SELECT * FROM analysis_reports
                WHERE template_id = ?
                ORDER BY created_at DESC
                LIMIT 1
            """, (template_id,))
            row = cursor.fetchone()
            if row:
                result = dict(row)
                # 解析 analyst_reports_json
                if result.get('analyst_reports_json'):
                    try:
                        result['analyst_reports'] = json.loads(result['analyst_reports_json'])
                    except:
                        result['analyst_reports'] = {}
                # 解析 formatted_market_data_json
                if result.get('formatted_market_data_json'):
                    try:
                        result['formatted_market_data'] = json.loads(result['formatted_market_data_json'])
                    except:
                        result['formatted_market_data'] = None
                return result
            return None

    def get_report_history(self, template_id: int, limit: int = 10) -> List[Dict[str, Any]]:
        """
        获取饰品的历史报告

        Args:
            template_id: 饰品模板 ID
            limit: 返回数量限制

        Returns:
            历史报告列表
        """
        with self._get_connection() as conn:
            cursor = conn.cursor()
            # 优先使用报告中的 item_name，如果为空则使用 items_index 中的 name
            cursor.execute("""
                SELECT r.*, COALESCE(r.item_name, i.name) as item_name
                FROM analysis_reports r
                LEFT JOIN items_index i ON r.template_id = i.template_id
                WHERE r.template_id = ?
                ORDER BY r.created_at DESC
                LIMIT ?
            """, (template_id, limit))
            return [dict(row) for row in cursor.fetchall()]

    # ==================== 自选列表管理 ====================
    def add_to_watchlist(self, template_id: int, target_price: float = None):
        """
        添加到自选列表

        Args:
            template_id: 饰品模板 ID
            target_price: 目标价格
        """
        with self._get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("""
                INSERT OR IGNORE INTO watchlist (template_id, target_price)
                VALUES (?, ?)
            """, (template_id, target_price))
            conn.commit()

    def remove_from_watchlist(self, template_id: int):
        """
        从自选列表移除

        Args:
            template_id: 饰品模板 ID
        """
        with self._get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("""
                DELETE FROM watchlist WHERE template_id = ?
            """, (template_id,))
            conn.commit()

    def get_watchlist(self) -> List[Dict[str, Any]]:
        """
        获取自选列表

        Returns:
            自选列表
        """
        with self._get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("""
                SELECT w.*, i.name, i.icon_url
                FROM watchlist w
                LEFT JOIN items_index i ON w.template_id = i.template_id
                ORDER BY w.added_at DESC
            """)
            return [dict(row) for row in cursor.fetchall()]

    def is_in_watchlist(self, template_id: int) -> bool:
        """
        检查是否在自选列表中

        Args:
            template_id: 饰品模板 ID

        Returns:
            是否在自选中
        """
        with self._get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("""
                SELECT 1 FROM watchlist WHERE template_id = ?
            """, (template_id,))
            return cursor.fetchone() is not None

    # ==================== 搜索历史管理 ====================
    def add_search_history(self, keyword: str, template_id: int = None):
        """
        添加搜索历史

        Args:
            keyword: 搜索关键词
            template_id: 直接访问的 template_id (可选)
        """
        with self._get_connection() as conn:
            cursor = conn.cursor()
            # 如果是 template_id 访问，先删除相同记录避免重复
            if template_id:
                cursor.execute("""
                    DELETE FROM search_history WHERE template_id = ?
                """, (template_id,))
            # 插入新记录
            cursor.execute("""
                INSERT INTO search_history (keyword, template_id)
                VALUES (?, ?)
            """, (keyword, template_id))
            conn.commit()

    def get_search_history(self, limit: int = 20) -> List[Dict[str, Any]]:
        """
        获取搜索历史

        Args:
            limit: 返回数量限制

        Returns:
            搜索历史列表
        """
        with self._get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("""
                SELECT * FROM search_history
                ORDER BY searched_at DESC
                LIMIT ?
            """, (limit,))
            return [dict(row) for row in cursor.fetchall()]

    def get_unique_search_keywords(self, limit: int = 20) -> List[str]:
        """
        获取唯一的关键词历史（用于自动补全）

        Args:
            limit: 返回数量限制

        Returns:
            关键词列表
        """
        with self._get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("""
                SELECT keyword FROM search_history
                WHERE keyword IS NOT NULL AND keyword != ''
                GROUP BY keyword
                ORDER BY MAX(searched_at) DESC
                LIMIT ?
            """, (limit,))
            return [row["keyword"] for row in cursor.fetchall()]

    def clear_search_history(self, days: int = 30):
        """
               清理搜索历史

        Args:
            days: 保留天数
        """
        expiry_time = datetime.now() - timedelta(days=days)

        with self._get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("""
                DELETE FROM search_history
                WHERE searched_at < ?
            """, (expiry_time.isoformat(),))
            conn.commit()

    # ==================== 统计与维护 ====================
    def get_stats(self) -> Dict[str, Any]:
        """
        获取数据库统计信息

        Returns:
            统计信息字典
        """
        with self._get_connection() as conn:
            cursor = conn.cursor()

            stats = {}

            cursor.execute("SELECT COUNT(*) FROM items_index")
            stats["items_count"] = cursor.fetchone()[0]

            cursor.execute("SELECT COUNT(*) FROM data_snapshots")
            stats["snapshots_count"] = cursor.fetchone()[0]

            cursor.execute("SELECT COUNT(*) FROM analysis_reports")
            stats["reports_count"] = cursor.fetchone()[0]

            cursor.execute("SELECT COUNT(*) FROM watchlist")
            stats["watchlist_count"] = cursor.fetchone()[0]

            cursor.execute("SELECT COUNT(*) FROM search_history")
            stats["search_history_count"] = cursor.fetchone()[0]

            return stats

    def vacuum(self):
        """优化数据库"""
        with self._get_connection() as conn:
            conn.execute("VACUUM")
            conn.commit()


# 便捷的单例访问函数
_db_instance = None


def get_db() -> DBManager:
    """获取数据库管理器单例"""
    global _db_instance
    if _db_instance is None:
        _db_instance = DBManager()
    return _db_instance


if __name__ == "__main__":
    # 测试代码
    print("测试数据库管理器...")

    db = DBManager(":memory:")  # 使用内存数据库测试

    # 测试饰品索引
    print("\n1. 测试饰品索引:")
    db.upsert_item(12345, "测试饰品", "test_hash", "https://example.com/icon.png")
    item = db.get_item(12345)
    print(f"饰品信息: {item}")

    # 测试快照缓存
    print("\n2. 测试快照缓存:")
    test_data = {"test": "data", "value": 42}
    db.save_snapshot(12345, "macro", test_data)
    cached = db.get_cached_snapshot(12345, "macro")
    print(f"缓存数据: {cached}")

    # 测试报告
    print("\n3. 测试分析报告:")
    db.save_report(12345, 75, "买入", "# 测试报告\n\n这是一份测试报告。")
    report = db.get_latest_report(12345)
    print(f"最新报告: {report}")

    # 测试自选
    print("\n4. 测试自选列表:")
    db.add_to_watchlist(12345, 1000.0)
    watchlist = db.get_watchlist()
    print(f"自选列表: {watchlist}")

    # 测试统计
    print("\n5. 数据库统计:")
    stats = db.get_stats()
    print(f"统计信息: {stats}")
