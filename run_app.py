"""
CS-Analyst Pro 启动脚本
运行 Streamlit 应用
"""

import subprocess
import sys
import os


def main():
    """启动 Streamlit 应用"""
    # 获取 app.py 的路径
    app_path = os.path.join(os.path.dirname(__file__), "app.py")

    print("🚀 启动 CS-Analyst Pro...")
    print(f"📱 访问地址: http://localhost:8501")
    print("=" * 50)

    # 运行 Streamlit
    sys.exit(subprocess.run(
        [sys.executable, "-m", "streamlit", "run", app_path],
        env=os.environ
    ).returncode)


if __name__ == "__main__":
    main()
