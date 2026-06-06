"""
🎉 Python+AI 全栈学习 - Day 1
作者：qiaoluheng | 日期：2026-06-06
"""
import httpx


def get_hitokoto() -> str:
    """获取一句随机的中文句子（无需翻墙）"""
    try:
        response = httpx.get("https://v1.hitokoto.cn/?c=k", timeout=5.0)
        response.raise_for_status()
        data = response.json()
        return f"💬 {data['hitokoto']}\n   —— {data.get('from', '佚名')}"
    except httpx.HTTPError as e:
        return f"❌ 请求失败：{e}"


def show_python_info() -> None:
    """打印 Python 环境信息"""
    import sys
    import platform
    print(f"🐍 Python 版本: {sys.version.split()[0]}")
    print(f"💻 运行平台: {platform.platform()}")
    print(f"📂 工作目录: {sys.path[0] or '当前目录'}")


if __name__ == "__main__":
    print("=" * 50)
    print("🎉 Hello, Python AI 全栈之旅！")
    print("=" * 50)
    show_python_info()
    print()
    print(get_hitokoto())
    print()
    print("=" * 50)
    print("✅ Day 1 环境验证成功！开启 92 天征程 🚀")
    print("=" * 50)
