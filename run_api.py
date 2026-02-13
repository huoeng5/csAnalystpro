# -*- coding: utf-8 -*-
"""
CS-Analyst Pro API 服务启动脚本
"""

import subprocess
import sys
import os

# 设置输出编码为 UTF-8
if sys.platform == "win32":
    import io
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
    sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding='utf-8')


def main():
    """启动 FastAPI 服务"""
    api_path = os.path.join(os.path.dirname(__file__), "api_server.py")

    print("=" * 60)
    print("[启动] CS-Analyst Pro API 服务...")
    print("=" * 60)
    print(f"[API] 地址: http://localhost:8000")
    print(f"[文档] http://localhost:8000/docs")
    print(f"[前端] http://localhost:8000/")
    print("=" * 60)

    # 运行 FastAPI 服务
    sys.exit(subprocess.run(
        [sys.executable, api_path],
        env=os.environ
    ).returncode)


if __name__ == "__main__":
    main()
