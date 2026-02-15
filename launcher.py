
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
