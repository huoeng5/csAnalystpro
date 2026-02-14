# -*- coding: utf-8 -*-
"""
CS-Analyst Pro Streamlit 应用
搜索与分析详情页
"""

import streamlit as st
import json
import os
from datetime import datetime
import re

import config
import csqaq_client
import main_workflow
import full_workflow
import db_manager


# ==================== 加载本地饰品数据 ====================
_local_items_data = {}

def load_local_items():
    """加载本地饰品数据"""
    global _local_items_data
    try:
        json_path = os.path.join(os.path.dirname(__file__), "API Documentation", "shipinID.json")
        with open(json_path, 'r', encoding='utf-8') as f:
            items = json.load(f)
            # 创建 id -> name 映射
            for item in items:
                item_id = item.get("id")
                item_name = item.get("name", "")
                if item_id:
                    _local_items_data[item_id] = item_name
    except Exception as e:
        print(f"[WARN] Failed to load local items: {e}")

load_local_items()


def get_item_name(template_id: int) -> str:
    """根据 template_id 获取饰品名称"""
    name = _local_items_data.get(template_id)
    if name:
        return name
    return f"ID: {template_id}"


# ==================== 页面配置 ====================
st.set_page_config(
    page_title="CS-Analyst Pro",
    page_icon="🎮",
    layout="wide",
    initial_sidebar_state="expanded"
)


# ==================== 初始化会话状态 ====================
def init_session_state():
    """初始化会话状态"""
    if "current_page" not in st.session_state:
        st.session_state.current_page = "search"
    if "selected_item" not in st.session_state:
        st.session_state.selected_item = None
    if "analysis_result" not in st.session_state:
        st.session_state.analysis_result = None
    if "show_analysts" not in st.session_state:
        st.session_state.show_analysts = {}
    if "show_market_popup" not in st.session_state:
        st.session_state.show_market_popup = False
    if "formatted_market_data" not in st.session_state:
        st.session_state.formatted_market_data = None
    if "show_analysis_popup" not in st.session_state:
        st.session_state.show_analysis_popup = False


init_session_state()


# ==================== 工具函数 ====================
def get_verdict_color(verdict: str) -> str:
    """获取投资建议对应的颜色"""
    verdict_map = {
        "强烈推荐": "#00C853",
        "买入": "#4CAF50",
        "持有": "#FFC107",
        "观望": "#FF9800",
        "卖出": "#F44336"
    }
    return verdict_map.get(verdict, "#9E9E9E")


def get_verdict_emoji(verdict: str) -> str:
    """获取投资建议对应的表情"""
    verdict_map = {
        "强烈推荐": "🚀",
        "买入": "📈",
        "持有": "✋",
        "观望": "👀",
        "卖出": "📉"
    }
    return verdict_map.get(verdict, "❓")


def format_price(price: float) -> str:
    """格式化价格"""
    if price is None:
        return "-"
    if price >= 10000:
        return f"¥{price/10000:.2f}万"
    return f"¥{price:.2f}"


def parse_item_name(wear_data: str) -> str:
    """从单品数据中提取饰品名称"""
    if "饰品名称：" in wear_data:
        start_idx = wear_data.find("饰品名称：") + 5
        end_idx = wear_data.find("，", start_idx)
        if end_idx > start_idx:
            return wear_data[start_idx:end_idx]
    return "未知饰品"


def parse_price_from_wear(wear_data: str) -> dict:
    """从单品数据中解析价格信息"""
    result = {
        "price_1d": None,
        "price_7d": None,
        "price_30d": None,
        "turnover": None,
        "sell_num": None,
        "buy_num": None
    }

    # 提取涨跌幅
    match = re.search(r"涨跌幅：(\d+)日([+-][\d.]+)%", wear_data)
    if match:
        result["price_1d"] = float(match.group(2))

    match = re.search(r"(\d+)日([+-][\d.]+)%,", wear_data)
    if match:
        days = int(match.group(1))
        if days == 7:
            result["price_7d"] = float(match.group(2))
        elif days == 30:
            result["price_30d"] = float(match.group(2))

    # 提取成交量
    match = re.search(r"成交量：(\d+)件", wear_data)
    if match:
        result["turnover"] = int(match.group(1))

    # 提取在售和求购
    match = re.search(r"在售(\d+)件，求购(\d+)件", wear_data)
    if match:
        result["sell_num"] = int(match.group(1))
        result["buy_num"] = int(match.group(2))

    return result


# ==================== API 搜索功能 ====================
def search_items_by_keyword(keyword: str) -> list:
    """
    通过 keyword 搜索饰品
    先从数据库搜索，如果没有结果则尝试通过 API 搜索
    """
    db = db_manager.get_db()

    # 记录搜索历史
    if keyword:
        db.add_search_history(keyword)

    results = db.search_items(keyword, limit=50)

    if results:
        return results

    # 如果数据库没有，尝试从 API 获取（需要实现搜索API）
    # 目前 CSQAQ API 可能没有搜索接口，暂时返回空列表
    return []


def get_search_suggestions(prefix: str) -> list:
    """获取搜索建议"""
    if not prefix or len(prefix) < 1:
        return []

    prefix_lower = prefix.lower()
    result = []

    # 从本地饰品数据中搜索
    for item_id, item_name in _local_items_data.items():
        if prefix_lower in item_name.lower():
            result.append(item_name)
            if len(result) >= 20:
                break

    # 如果本地数据不够，从数据库补充
    if len(result) < 10:
        db = db_manager.get_db()
        # 从搜索历史中获取匹配的关键词
        history_keywords = db.get_unique_search_keywords(limit=100)
        for kw in history_keywords:
            if prefix_lower in kw.lower() and kw not in result:
                result.append(kw)
                if len(result) >= 20:
                    break

        # 从饰品名称中获取
        suggestions = db.search_items(prefix, limit=10)
        for item in suggestions:
            name = item.get("name", "")
            if name and name not in result:
                result.append(name)
                if len(result) >= 20:
                    break

    return result[:15]


def record_template_id_access(template_id: int):
    """记录 Template ID 访问历史"""
    db = db_manager.get_db()
    db.add_search_history("", template_id)


# ==================== 导航功能 ====================
def navigate_to_detail(template_id: int):
    """导航到详情页"""
    # 记录 Template ID 访问历史
    record_template_id_access(template_id)

    st.session_state.selected_item = {
        "template_id": template_id,
        "name": f"Template ID {template_id}"
    }
    st.session_state.current_page = "detail"
    st.session_state.analysis_result = None
    st.session_state.show_analysts = {}
    st.rerun()


def navigate_to_search():
    """导航到搜索页"""
    st.session_state.current_page = "search"
    st.session_state.selected_item = None
    st.session_state.analysis_result = None
    st.rerun()


# ==================== 页面组件 ====================
def render_header():
    """渲染页面头部"""
    st.markdown("""
    <div style='background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                padding: 1.5rem; border-radius: 10px; margin-bottom: 1rem;
                color: white; text-align: center;'>
        <h1 style='margin: 0; font-size: 2.5rem;'>🎮 CS-Analyst Pro</h1>
        <p style='margin: 0.5rem 0 0; opacity: 0.9;'>基于 5+1 专家团的 CS2 饰品智能投资分析系统</p>
    </div>
    """, unsafe_allow_html=True)


def render_market_summary():
    """渲染市场摘要信息"""
    client = csqaq_client.get_client()
    macro_data = client.fetch_current_data()

    if macro_data and "data" in macro_data:
        data = macro_data["data"]
        cols = st.columns(4)

        # 获取子指数数据 (取第一个作为主指数)
        sub_index_data = data.get("sub_index_data", [])
        if sub_index_data and len(sub_index_data) > 0:
            main_index = sub_index_data[0]
            index_value = main_index.get("market_index", 0)
            index_change = main_index.get("chg_rate", 0)
        else:
            index_value = 0
            index_change = 0

        with cols[0]:
            st.metric(
                "市场指数",
                f"{index_value:.2f}",
                f"{index_change:.2f}%"
            )

        with cols[1]:
            emotion_map = {"low": "恐惧", "medium": "平稳", "high": "贪婪"}
            greedy_status = data.get("greedy_status", {})
            if isinstance(greedy_status, dict):
                emotion_level = greedy_status.get("level", "medium")
            else:
                emotion_level = "medium"
            emotion = emotion_map.get(emotion_level, "未知")
            st.metric("市场情绪", emotion)

        with cols[2]:
            online_data = data.get("online_number", {})
            if isinstance(online_data, dict):
                online = online_data.get("current_number", 0)
            else:
                online = 0
            st.metric("在线人数", f"{online}万")

        with cols[3]:
            online_data = data.get("online_number", {})
            if isinstance(online_data, dict):
                peak = online_data.get("today_peak", 0)
            else:
                peak = 0
            st.metric("峰值人数", f"{peak}万")


def render_search_page():
    """渲染搜索页"""
    st.session_state.current_page = "search"

    # 搜索输入
    st.markdown("### 🔍 饰品搜索")
    st.markdown("输入饰品名称关键词进行搜索")

    # 使用 selectbox 实现联想搜索
    # 获取所有饰品名称列表
    all_item_names = list(_local_items_data.values())

    # 搜索选择框
    selected_name = st.selectbox(
        "选择或输入饰品名称",
        options=all_item_names,
        index=None,
        placeholder="输入关键词搜索饰品...",
        key="search_selectbox"
    )

    # 搜索按钮
    search_button = st.button("🔍 搜索", type="primary")

    # 清空历史按钮
    if st.button("🗑️ 清空搜索历史"):
        db = db_manager.get_db()
        db.clear_search_history(days=0)
        st.success("搜索历史已清空")
        st.rerun()

    # 处理选择框选择
    if selected_name or search_button:
        if selected_name:
            # 查找对应的 template_id
            for tid, name in _local_items_data.items():
                if name == selected_name:
                    navigate_to_detail(tid)
                    break

    # Template ID 快速输入
    st.markdown("---")

    # 显示最近搜索历史
    st.markdown("#### 📜 最近搜索")

    db = db_manager.get_db()
    recent_searches = db.get_search_history(limit=10)

    if recent_searches:
        for row in range(0, len(recent_searches), 4):
            cols = st.columns(4)
            for col_idx in range(4):
                idx = row + col_idx
                if idx < len(recent_searches):
                    search = recent_searches[idx]
                    keyword = search.get("keyword", "")
                    template_id = search.get("template_id")

                    with cols[col_idx]:
                        if template_id:
                            # Template ID 访问记录 - 显示饰品名称
                            item_name = get_item_name(template_id)
                            display_name = item_name[:12] + "..." if len(item_name) > 12 else item_name
                            if st.button(display_name, key=f"recent_tid_{idx}", use_container_width=True):
                                navigate_to_detail(template_id)
                        elif keyword:
                            # 关键词搜索记录
                            display_name = keyword[:12] + "..." if len(keyword) > 12 else keyword
                            if st.button(display_name, key=f"recent_kw_{idx}", use_container_width=True):
                                st.session_state.search_query_input = keyword
                                st.rerun()
    else:
        st.info("暂无搜索历史")

    # 我的收藏
    st.markdown("---")
    st.markdown("#### ⭐ 我的收藏")

    db = db_manager.get_db()
    watchlist = db.get_watchlist()

    if watchlist:
        # 显示收藏的饰品（最多显示6个）
        display_items = watchlist[:6]
        cols = st.columns(min(len(display_items), 3))
        for i, item in enumerate(display_items):
            template_id = item.get("template_id")
            name = item.get("name") or get_item_name(template_id)
            display_name = name[:10] + "..." if len(name) > 10 else name
            col_idx = i % 3
            with cols[col_idx]:
                # 两列布局：左边跳转按钮，右边取消按钮
                btn_col, del_col = st.columns([4, 1])
                with btn_col:
                    if st.button(f"📌 {display_name}", key=f"watchlist_{template_id}", use_container_width=True):
                        navigate_to_detail(template_id)
                with del_col:
                    if st.button("❌", key=f"del_watchlist_{template_id}", help="取消收藏"):
                        db.remove_from_watchlist(template_id)
                        st.rerun()
    else:
        st.caption("暂无收藏，点击详情页的「☆ 添加收藏」按钮收藏饰品")


# ==================== 饰品卡片组件 ====================
def render_item_card(item: dict, show_actions: bool = True):
    """渲染饰品卡片"""
    name = item.get("name", "未知饰品")
    template_id = item.get("template_id")
    icon_url = item.get("icon_url")
    last_analyzed = item.get("last_analyzed_at")

    # 获取最新的分析报告
    db = db_manager.get_db()
    latest_report = db.get_latest_report(template_id)

    card_container = st.container()

    with card_container:
        # 卡片样式
        bg_color = "#f8f9fa" if not latest_report else "#e8f5e9"

        st.markdown(f"""
        <div style='background: {bg_color}; padding: 1rem; border-radius: 10px;
                    border: 1px solid #dee2e6; margin-bottom: 0.5rem;'>
        """, unsafe_allow_html=True)

        col1, col2 = st.columns([4, 1])

        with col1:
            if icon_url:
                st.markdown(f'<img src="{icon_url}" width="64" style="float: left; margin-right: 10px;">', unsafe_allow_html=True)

            st.markdown(f"**{name}**")
            st.caption(f"Template ID: {template_id}")

            if last_analyzed:
                try:
                    dt = datetime.fromisoformat(last_analyzed)
                    st.caption(f"最后分析: {dt.strftime('%Y-%m-%d %H:%M')}")
                except:
                    pass

        with col2:
            if latest_report:
                verdict = latest_report.get("verdict", "观望")
                score = latest_report.get("score", 50)
                emoji = get_verdict_emoji(verdict)
                color = get_verdict_color(verdict)

                st.markdown(f"""
                <div style='text-align: center; background: {color}; color: white;
                            padding: 0.5rem; border-radius: 5px; margin-bottom: 0.5rem;'>
                    <div style='font-size: 1.5rem;'>{emoji}</div>
                    <div style='font-size: 0.8rem;'>{verdict}</div>
                    <div style='font-size: 1.2rem; font-weight: bold;'>{score}</div>
                </div>
                """, unsafe_allow_html=True)

        if show_actions:
            st.button(
                "📊 查看详情",
                key=f"view_{template_id}",
                use_container_width=True
            )

        st.markdown("</div>", unsafe_allow_html=True)


# ==================== 详情页组件 ====================
def render_detail_page():
    """渲染详情页"""
    st.session_state.current_page = "detail"

    if not st.session_state.selected_item:
        navigate_to_search()
        return

    template_id = st.session_state.selected_item["template_id"]

    # 返回按钮
    st.button("← 返回搜索", on_click=navigate_to_search)

    # 尝试获取饰品信息
    db = db_manager.get_db()
    item_info = db.get_item(template_id)

    # 饰品名称（靠左显示）
    if item_info and item_info.get("name"):
        name = item_info["name"]
        st.session_state.selected_item["name"] = name
        st.markdown(f"### 🎯 {name}")
        st.caption(f"Template ID: {template_id}")
    else:
        # 尝试从本地数据获取名称
        name = get_item_name(template_id)
        if name and name != f"ID: {template_id}":
            st.session_state.selected_item["name"] = name
            st.markdown(f"### 🎯 {name}")
            st.caption(f"Template ID: {template_id}")
        else:
            st.markdown(f"### 🎯 Template ID: {template_id}")

    # 检查是否有缓存的分析结果
    latest_report = db.get_latest_report(template_id)

    st.markdown("---")

    # 选项卡
    tab1, tab2 = st.tabs(["📊 深度诊断", "📜 历史记录"])

    with tab1:
        render_analysis_tab(template_id, latest_report)

    with tab2:
        render_history_tab(template_id)


def render_analysis_tab(template_id: int, latest_report: dict = None):
    """渲染分析选项卡"""
    st.markdown("#### 🤖 AI 专家团队深度诊断")

    # 分析按钮行
    col1, col2 = st.columns([3, 1])
    with col1:
        analyze_button = st.button(
            "🔍 开始深度诊断",
            type="primary",
            use_container_width=True,
            key=f"analyze_{template_id}"
        )

    with col2:
        # 添加到自选
        db = db_manager.get_db()
        is_watched = db.is_in_watchlist(template_id)

        if is_watched:
            st.button(
                "★ 已收藏",
                use_container_width=True,
                disabled=True
            )
        else:
            st.button(
                "☆ 添加收藏",
                on_click=lambda tid=template_id: db.add_to_watchlist(tid),
                use_container_width=True
            )

    # 执行分析
    if analyze_button:
        with st.spinner("AI 专家团队正在会诊..."):
            try:
                workflow = full_workflow.get_full_workflow()
                # 先获取格式化数据并保存到 session_state
                data_workflow = main_workflow.get_workflow()
                formatted_data = data_workflow.get_formatted_data(template_id)
                st.session_state.formatted_market_data = formatted_data

                # 执行分析
                result = workflow.analyze_by_template_id(template_id)
                st.session_state.analysis_result = result
                st.session_state.show_analysis_popup = True

                # 显示分析完成提示
                st.balloons()
                st.success("✅ 分析完成！即将显示详细报告...")

            except Exception as e:
                st.error(f"分析失败: {str(e)}")

    # 显示分析结果弹窗
    analysis_result = st.session_state.analysis_result

    if not analysis_result and latest_report:
        # 使用缓存的报告并保存到 session_state
        analysis_result = {
            "template_id": template_id,
            "score": latest_report.get("score", 50),
            "verdict": latest_report.get("verdict", "观望"),
            "final_report": latest_report.get("full_markdown", ""),
            "analyst_reports": latest_report.get("analyst_reports") or {}
        }
        st.session_state.analysis_result = analysis_result

        # 从数据库读取市场数据（无需重新请求 API）
        if latest_report.get("formatted_market_data"):
            st.session_state.formatted_market_data = latest_report["formatted_market_data"]

    # 显示弹窗或已有结果时显示快捷按钮
    if analysis_result:
        if st.session_state.get("show_analysis_popup"):
            show_analysis_popup(
                analysis_result,
                template_id,
                st.session_state.formatted_market_data
            )

        # 显示完整报告弹窗
        if st.session_state.get("show_full_report"):
            show_full_report_dialog(analysis_result, template_id)

        # 快捷操作区
        st.markdown("---")
        # 绿色查看分析报告按钮
        st.markdown("""
        <style>
        .green-btn-wrapper div[data-testid="stButton"] > button {
            background-color: #4CAF50 !important;
            border-color: #4CAF50 !important;
            color: white !important;
        }
        .green-btn-wrapper div[data-testid="stButton"] > button:hover {
            background-color: #45a049 !important;
            border-color: #45a049 !important;
        }
        </style>
        """, unsafe_allow_html=True)
        st.markdown('<div class="green-btn-wrapper">', unsafe_allow_html=True)
        if st.button("📊 查看分析报告", use_container_width=True):
            st.session_state.show_analysis_popup = True
            st.rerun()
        st.markdown('</div>', unsafe_allow_html=True)
    else:
        st.info("💡 点击「开始深度诊断」获取 AI 专家团队分析结果")


def render_final_verdict(result: dict):
    """渲染最终建议"""
    score = result.get("score", 50)
    verdict = result.get("verdict", "观望")
    emoji = get_verdict_emoji(verdict)
    color = get_verdict_color(verdict)

    # 根据分数设置进度条颜色
    if score >= 80:
        bar_color = "#00C853"
    elif score >= 60:
        bar_color = "#4CAF50"
    elif score >= 40:
        bar_color = "#FFC107"
    else:
        bar_color = "#F44336"

    st.markdown(f"""
    <div style='background: {color}; padding: 2rem; border-radius: 15px;
                text: align: center; color: white; margin: 1rem 0; box-shadow: 0 4px 15px rgba(0,0,0,0.2);'>
        <h2 style='margin: 0;'>{emoji} 综合投资建议</h2>
        <div style='font-size: 3rem; font-weight: bold; margin: 1rem 0;'>{verdict}</div>
        <div style='font-size: 1.5rem;'>综合评分</div>
        <div style='font-size: 4rem; font-weight: bold; margin: 0.5rem 0;'>{score}/100</div>
    </div>

    <div style='margin: 1rem 0;'>
        <div style='background: #f0f0f0; border-radius: 10px; height: 30px; overflow: hidden;'>
            <div style='background: {bar_color}; width: {score}%; height: 100%;
                        display: flex; align-items: center; justify-content: center;
                        color: white; font-weight: bold;'>
                {score}%
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)


@st.dialog("🎯 AI 专家团队投资分析报告", width="large")
def show_analysis_popup(result: dict, template_id: int, formatted_data: dict = None):
    """弹窗显示分析结果"""
    # 重置弹窗标志，防止重复弹出
    st.session_state.show_analysis_popup = False

    # 顶部综合建议
    score = result.get("score", 50)
    verdict = result.get("verdict", "观望")
    emoji = get_verdict_emoji(verdict)
    color = get_verdict_color(verdict)

    # 根据分数设置进度条颜色
    if score >= 80:
        bar_color = "#00C853"
    elif score >= 60:
        bar_color = "#4CAF50"
    elif score >= 40:
        bar_color = "#FFC107"
    else:
        bar_color = "#F44336"

    st.markdown(f"""
    <div style='background: linear-gradient(135deg, {color} 0%, {color}dd 100%);
                padding: 1.5rem; border-radius: 15px; text-align: center;
                color: white; margin-bottom: 1.5rem; box-shadow: 0 4px 15px rgba(0,0,0,0.3);'>
        <h2 style='margin: 0;'>{emoji} 综合投资建议</h2>
        <div style='font-size: 2.5rem; font-weight: bold; margin: 0.8rem 0;'>{verdict}</div>
        <div style='font-size: 3.5rem; font-weight: bold;'>{score}/100</div>
    </div>
    """, unsafe_allow_html=True)

    # 进度条
    st.progress(score / 100)

    # 总分析师报告（核心结论）
    if "analyst_reports" in result:
        reports = result["analyst_reports"]
        st.markdown("### 👑 总分析师决策")
        st.markdown(reports.get("head", "暂无数据"))

        st.markdown("---")

        # 专家团队详细报告（可折叠）
        st.markdown("### 📋 专家团队详细报告")

        col1, col2 = st.columns(2)

        with col1:
            with st.expander("🌍 宏观市场分析师"):
                st.markdown(reports.get("macro", "暂无数据"))
            with st.expander("🎯 单一饰品分析师"):
                st.markdown(reports.get("wear", "暂无数据"))
            with st.expander("📦 品类分析师"):
                st.markdown(reports.get("category", "暂无数据"))

        with col2:
            with st.expander("⚖️ 供需关系分析师"):
                st.markdown(reports.get("supply_demand", "暂无数据"))
            with st.expander("💰 租赁分析师"):
                st.markdown(reports.get("lease", "暂无数据"))

    # 市场数据摘要
    if formatted_data:
        st.markdown("---")
        st.markdown("### 📊 市场数据摘要")

        data_col1, data_col2 = st.columns(2)
        with data_col1:
            st.caption("**宏观数据**")
            st.caption(formatted_data.get("macro", "暂无")[:200] + "...")
            st.caption("**单品数据**")
            st.caption(formatted_data.get("wear", "暂无")[:200] + "...")
            st.caption("**品类数据**")
            st.caption(formatted_data.get("category", "暂无")[:200] + "...")

        with data_col2:
            st.caption("**供需数据**")
            st.caption(formatted_data.get("supply_demand", "暂无")[:200] + "...")
            st.caption("**租赁数据**")
            st.caption(formatted_data.get("lease", "暂无")[:200] + "...")

    # 导出按钮
    st.markdown("---")
    col1, col2, col3 = st.columns(3)
    with col1:
        report_text = result.get("final_report", "")
        st.download_button(
            "📥 导出 Markdown",
            report_text,
            file_name=f"{template_id}_report.md",
            mime="text/markdown",
            use_container_width=True
        )
    with col2:
        if st.button("📋 查看完整报告", use_container_width=True):
            st.session_state.show_full_report = True
            st.rerun()
    with col3:
        if st.button("✖️ 关闭", use_container_width=True):
            st.session_state.show_analysis_popup = False
            st.rerun()


@st.dialog("📄 完整分析报告", width="large")
def show_full_report_dialog(result: dict, template_id: int):
    """弹窗显示完整报告"""
    st.session_state.show_full_report = False

    report_text = result.get("final_report", "")
    if report_text:
        st.markdown(report_text)
    else:
        st.info("暂无完整报告内容")

    st.markdown("---")
    if st.button("✖️ 返回", use_container_width=True):
        st.session_state.show_analysis_popup = True
        st.rerun()


def render_market_data_tab(template_id: int):
    """渲染市场数据选项卡"""
    st.markdown("#### 📈 市场数据详情")

    workflow = main_workflow.get_workflow()
    formatted_data = workflow.get_formatted_data(template_id)

    # 显示格式化数据
    for key, data in formatted_data.items():
        title_map = {
            "macro": "🌍 宏观数据",
            "wear": "🎯 单品数据",
            "category": "📦 品类数据",
            "supply_demand": "⚖️ 供需数据",
            "lease": "💰 租赁数据"
        }

        with st.expander(title_map.get(key, key)):
            st.markdown(data)


def render_history_tab(template_id: int):
    """渲染历史记录选项卡"""
    st.markdown("#### 📜 分析历史")

    db = db_manager.get_db()
    history = db.get_report_history(template_id, limit=10)

    if not history:
        st.info("暂无分析历史记录")
        return

    for report in history:
        item_name = report.get('item_name', '') or get_item_name(template_id)
        created_at = report.get('created_at', '未知时间')
        if created_at:
            # 格式化时间显示（SQLite CURRENT_TIMESTAMP 是 UTC 时间）
            try:
                # 替换空格为 T 以兼容 SQLite 格式
                created_at_iso = created_at.replace(' ', 'T')
                dt = datetime.fromisoformat(created_at_iso)
                # SQLite CURRENT_TIMESTAMP 是 UTC，转换为本地时间
                from datetime import timedelta
                local_dt = dt + timedelta(hours=8)  # UTC+8
                created_at = local_dt.strftime('%Y-%m-%d %H:%M')
            except:
                pass

        with st.expander(
            f"📅 {created_at} | {item_name} | "
            f"{report.get('verdict', '未知')} ({report.get('score', 0)}/100)"
        ):
            st.markdown(report.get('full_markdown', ''))


# ==================== 侧边栏 ====================
def render_sidebar():
    """渲染侧边栏"""
    with st.sidebar:
        st.markdown("## ⚙️ 系统设置")

        # API 配置表单
        st.markdown("### API 配置")

        with st.form("config_form"):
            csqaq_key = st.text_input(
                "CSQAQ API Key",
                value=config.CSQAQ_API_KEY if config.CSQAQ_API_KEY != "your_csqaq_api_key_here" else "",
                type="password",
                placeholder="输入 CSQAQ API Key"
            )
            llm_key = st.text_input(
                "LLM API Key",
                value=config.LLM_API_KEY if config.LLM_API_KEY != "your_llm_api_key_here" else "",
                type="password",
                placeholder="输入 LLM API Key"
            )
            llm_base_url = st.text_input(
                "LLM Base URL",
                value=config.LLM_BASE_URL or "",
                placeholder="例如: https://api.openai.com/v1"
            )
            llm_model = st.text_input(
                "LLM Model",
                value=config.LLM_MODEL or "",
                placeholder="例如: gpt-4"
            )

            submitted = st.form_submit_button("💾 保存配置", use_container_width=True)

            if submitted:
                # 更新配置
                import re
                try:
                    config_path = "config.py"
                    with open(config_path, 'r', encoding='utf-8') as f:
                        content = f.read()

                    # CSQAQ API Key - 始终更新
                    new_csqaq = csqaq_key if csqaq_key else "your_csqaq_api_key_here"
                    content = re.sub(
                        r'CSQAQ_API_KEY = ".*?"',
                        f'CSQAQ_API_KEY = "{new_csqaq}"',
                        content
                    )
                    config.CSQAQ_API_KEY = new_csqaq

                    # LLM API Key - 始终更新
                    new_llm_key = llm_key if llm_key else "your_llm_api_key_here"
                    content = re.sub(
                        r'LLM_API_KEY = ".*?"',
                        f'LLM_API_KEY = "{new_llm_key}"',
                        content
                    )
                    config.LLM_API_KEY = new_llm_key

                    # LLM Base URL - 始终更新
                    content = re.sub(
                        r'LLM_BASE_URL = ".*?"',
                        f'LLM_BASE_URL = "{llm_base_url}"',
                        content
                    )
                    config.LLM_BASE_URL = llm_base_url

                    # LLM Model - 始终更新
                    content = re.sub(
                        r'LLM_MODEL = ".*?"',
                        f'LLM_MODEL = "{llm_model}"',
                        content
                    )
                    config.LLM_MODEL = llm_model

                    with open(config_path, 'w', encoding='utf-8') as f:
                        f.write(content)

                    st.session_state.config_saved = True
                    st.rerun()
                except Exception as e:
                    st.error(f"保存失败: {str(e)}")

        # 显示保存成功提示
        if st.session_state.get("config_saved"):
            st.success("✅ 配置已保存")
            st.session_state.config_saved = False

        # 显示配置状态
        st.markdown("### 配置状态")
        col1, col2 = st.columns(2)
        with col1:
            if config.CSQAQ_API_KEY and config.CSQAQ_API_KEY != "your_csqaq_api_key_here":
                st.success("✅ CSQAQ")
            else:
                st.error("❌ CSQAQ")
        with col2:
            if config.LLM_API_KEY and config.LLM_API_KEY != "your_llm_api_key_here":
                st.success("✅ LLM")
            else:
                st.warning("⚠️ LLM")

        st.markdown("---")

        # 数据库统计
        st.markdown("### 📊 数据库统计")
        db = db_manager.get_db()
        stats = db.get_stats()

        # 中文标题映射
        title_map = {
            "items_count": "饰品数量",
            "snapshots_count": "数据快照",
            "reports_count": "分析报告",
            "watchlist_count": "自选收藏",
            "search_history_count": "搜索历史"
        }

        for key, value in stats.items():
            title = title_map.get(key, key.replace("_", " ").title())
            st.metric(title, value)

        st.markdown("---")

        # 快速链接
        st.markdown("### 🔗 快速链接")
        st.button("🔄 清除缓存", on_click=lambda: db.clear_old_snapshots(days=0))
        st.button("🗑️ 清空数据库", on_click=lambda: clear_database())

        st.markdown("---")

        st.markdown("""
        <div style='text-align: center; font-size: 0.8rem; color: #666;'>
            CS-Analyst Pro v1.0<br>
            基于 5+1 专家团架构
        </div>
        """, unsafe_allow_html=True)


def clear_database():
    """清空数据库（需要确认）"""
    if st.session_state.get("confirm_clear"):
        db = db_manager.get_db()
        conn = db._get_connection()
        cursor = conn.cursor()

        cursor.execute("DELETE FROM data_snapshots")
        cursor.execute("DELETE FROM analysis_reports")
        cursor.execute("DELETE FROM watchlist")
        cursor.execute("DELETE FROM search_history")

        conn.commit()
        st.session_state.confirm_clear = False
        st.success("数据库已清空")
        st.rerun()
    else:
        st.session_state.confirm_clear = True
        st.warning("再次点击确认清空数据库！")


# ==================== 主函数 ====================
def main():
    """主函数"""
    render_header()
    render_sidebar()

    # 根据当前页面渲染内容
    if st.session_state.current_page == "search":
        render_search_page()
    elif st.session_state.current_page == "detail":
        render_detail_page()
    else:
        render_search_page()


if __name__ == "__main__":
    main()
