"""
CS-Analyst Pro 打包脚本
使用 PyInstaller 将项目打包为可执行文件
"""

import os
import sys
import shutil
import subprocess

# 项目根目录
PROJECT_DIR = os.path.dirname(os.path.abspath(__file__))

# 打包输出目录
OUTPUT_DIR = r"D:\exe9"

# 需要打包的文件
DATA_FILES = [
    "app.py",
    "analyst_agents.py",
    "cache_manager.py",
    "config.py",
    "csqaq_client.py",
    "data_formatter.py",
    "db_manager.py",
    "full_workflow.py",
    "main_workflow.py",
    "prompts.py",
    "api_server.py",
    "Local_Schema.sql",
    "static",
    "API Documentation",
]

# 启动脚本
LAUNCHER_SCRIPT = r'''
import os
import sys
import time
import threading

def get_base_path():
    """获取基础路径 - 打包后数据文件在 _internal 目录"""
    if getattr(sys, 'frozen', False):
        return os.path.join(os.path.dirname(sys.executable), "_internal")
    else:
        return os.path.dirname(os.path.abspath(__file__))

def wait_for_server(url: str, timeout: float = 30.0):
    import urllib.request
    import urllib.error
    start_time = time.time()
    while time.time() - start_time < timeout:
        try:
            urllib.request.urlopen(url, timeout=1)
            return True
        except (urllib.error.URLError, ConnectionRefusedError, TimeoutError, Exception):
            time.sleep(0.5)
    return False

def open_browser(url: str):
    """在后台线程中打开浏览器"""
    if wait_for_server(url):
        try:
            os.startfile(url)
        except:
            try:
                import subprocess
                subprocess.run(["cmd", "/c", "start", url], check=False)
            except:
                pass

def check_single_instance():
    """检查是否已有实例运行"""
    import socket
    lock_socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    try:
        lock_socket.bind(('127.0.0.1', 18501))
        return lock_socket
    except:
        print("[警告] 已有实例在运行，退出...")
        sys.exit(0)

def run_api_server():
    """在后台线程运行 API 服务"""
    try:
        import uvicorn
        from api_server import app
        uvicorn.run(app, host="127.0.0.1", port=8000, log_level="error")
    except Exception as e:
        print(f"[后端错误] {e}")

def run_streamlit():
    """运行 Streamlit 服务"""
    try:
        from streamlit.web import cli as stcli
        from streamlit.runtime.scriptrunner import magic_funcs

        app_path = os.path.join(get_base_path(), "app.py")
        sys.argv = [
            "streamlit",
            "run", app_path,
            "--server.port", "8501",
            "--server.headless", "true",
            "--browser.gatherUsageStats", "false",
            "--global.developmentMode", "false"
        ]
        stcli.main()
    except Exception as e:
        print(f"[前端错误] {e}")

def main():
    base_path = get_base_path()

    # 单实例检测
    lock_socket = check_single_instance()

    # 切换到应用目录
    os.chdir(base_path)

    # 设置环境变量
    os.environ['STREAMLIT_SERVER_PORT'] = '8501'
    os.environ['STREAMLIT_SERVER_HEADLESS'] = 'true'

    # 在后台线程启动 API 服务
    print("[后端] 启动 API 服务...")
    api_thread = threading.Thread(target=run_api_server, daemon=True)
    api_thread.start()

    # 在后台线程打开浏览器
    url = "http://localhost:8501"
    browser_thread = threading.Thread(target=open_browser, args=(url,), daemon=True)
    browser_thread.start()

    print("\n" + "=" * 50)
    print("  CS-Analyst Pro 已启动")
    print(f"  访问地址: {url}")
    print("  关闭此窗口即可退出")
    print("=" * 50 + "\n")

    try:
        run_streamlit()
    except KeyboardInterrupt:
        pass
    finally:
        print("\n[退出] 正在关闭服务...")
        lock_socket.close()

if __name__ == "__main__":
    main()
'''


def build():
    print("=" * 50)
    print("  CS-Analyst Pro 打包脚本")
    print("=" * 50)

    # 创建启动脚本
    launcher_path = os.path.join(PROJECT_DIR, "launcher.py")
    with open(launcher_path, "w", encoding="utf-8") as f:
        f.write(LAUNCHER_SCRIPT)
    print(f"[创建] launcher.py")

    # 构建 PyInstaller 命令
    cmd = [
        sys.executable, "-m", "PyInstaller",
        "--onedir",
        "--console",
        "--name=CS-Analyst-Pro",
        f"--distpath={OUTPUT_DIR}",
        "--workpath=build",
        "--specpath=build",
        "--clean",
        "--noconfirm",
        # 隐藏导入
        "--hidden-import=streamlit",
        "--hidden-import=streamlit.web.cli",
        "--hidden-import=streamlit.runtime.scriptrunner",
        "--hidden-import=streamlit.__main__",
        "--hidden-import=pandas",
        "--hidden-import=altair",
        "--hidden-import=requests",
        "--hidden-import=fastapi",
        "--hidden-import=uvicorn",
        "--collect-all=streamlit",
    ]

    # 添加数据文件
    for src in DATA_FILES:
        src_path = os.path.join(PROJECT_DIR, src)
        if os.path.exists(src_path):
            if os.path.isdir(src_path):
                # 目录需要保持目录结构
                cmd.append(f"--add-data={src_path};{src}")
            else:
                cmd.append(f"--add-data={src_path};.")
        else:
            print(f"[警告] 文件不存在: {src}")

    # 添加启动脚本
    cmd.append(launcher_path)

    print(f"\n[目录] {OUTPUT_DIR}")
    print(f"[命令] PyInstaller...")

    # 执行打包
    result = subprocess.run(cmd, cwd=PROJECT_DIR)

    if result.returncode != 0:
        print("[错误] 打包失败")
        return False

    # 创建默认配置文件 (空模板，不包含API Key)
    print("\n[配置] 创建配置文件...")
    config_dst = os.path.join(OUTPUT_DIR, "CS-Analyst-Pro", "config.ini")

    with open(config_dst, "w", encoding="utf-8") as f:
        f.write("""# CS-Analyst Pro 配置文件
# 请填写您的 API Key

[API]
# CSQAQ API Key (从 https://csqaq.com 获取)
csqaq_api_key =

# CSQAQ API 基础 URL (一般不需要修改)
csqaq_base_url = https://api.csqaq.com

# LLM API Key (DeepSeek / OpenAI 等)
llm_api_key =

# LLM API 基础 URL
# DeepSeek: https://api.deepseek.com
# OpenAI: https://api.openai.com/v1
llm_base_url = https://api.deepseek.com

# LLM 模型名称
# DeepSeek: deepseek-chat
# OpenAI: gpt-4o
llm_model = deepseek-chat
""")
    print(f"  - config.ini (空模板) -> {config_dst}")

    print("\n" + "=" * 50)
    print("[完成] 打包成功!")
    print(f"[位置] {OUTPUT_DIR}\\CS-Analyst-Pro")
    print("\n[需要] 首次运行前请编辑 config.ini 填写 API Key")
    print("=" * 50)

    return True


if __name__ == "__main__":
    build()
