"""
微信AI伴侣 - 主入口文件
作者: 实训小组
功能: 启动微信机器人服务
"""

import os
import sys

# 将项目根目录加入路径
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def main():
    """主函数 - 初始化并启动服务"""
    print("=" * 40)
    print("  微信AI伴侣 - 启动中...")
    print("=" * 40)
    print("\n[提示] 请先完成以下配置:")
    print("  1. 在 config/settings.py 中填入 API Key")
    print("  2. 确认微信扫码登录")
    print("  3. 运行: python src/main.py")
    print("\n" + "=" * 40)


if __name__ == "__main__":
    main()
