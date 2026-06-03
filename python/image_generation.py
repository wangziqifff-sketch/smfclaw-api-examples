#!/usr/bin/env python3
"""
闪码付聚合API 图片生成调用示例
===============================
本示例展示如何通过闪码付聚合API (api.smfclaw.cn) 调用 GPT-Image-2 模型生成图片。
GPT-Image-2 是基于 GPT 架构的最新多模态图片生成模型，可根据文本描述生成高质量图片。

特点:
  - 国内直连闪码付聚合API，无需翻墙
  - 文本到图片的端到端生成
  - 支持多种图片风格和尺寸
  - OpenAI 兼容接口，调用方式简单

支持的图片尺寸:
  - 1024x1024 (方形，默认)
  - 1792x1024 (宽屏)
  - 1024x1792 (竖屏)

运行方式:
  1. 设置 API Key:  export SMFCLAW_API_KEY="your-key"
  2. 运行:          python image_generation.py
"""

import os
import base64
from datetime import datetime
from openai import OpenAI

# ============================================================
# 配置闪码付聚合API
# 官网: https://api.smfclaw.cn
# ============================================================

API_KEY = os.environ.get("SMFCLAW_API_KEY", "your-api-key-here")
BASE_URL = os.environ.get("SMFCLAW_BASE_URL", "https://api.smfclaw.cn/v1")
IMAGE_MODEL = "gpt-image-2"  # GPT-Image-2 图片生成模型

# 输出目录
OUTPUT_DIR = os.path.join(os.path.dirname(__file__), "..", "output")
os.makedirs(OUTPUT_DIR, exist_ok=True)

client = OpenAI(
    api_key=API_KEY,
    base_url=BASE_URL,
)


def generate_image(
    prompt: str,
    size: str = "1024x1024",
    quality: str = "standard",
    n: int = 1,
) -> list:
    """
    调用闪码付聚合API的 GPT-Image-2 模型生成图片。

    参数:
        prompt:  图片描述文本（中文或英文）
        size:    图片尺寸，可选 "1024x1024", "1792x1024", "1024x1792"
        quality: 图片质量，"standard" 或 "hd"
        n:       生成数量（1-10）

    返回:
        包含图片 URL 或 base64 数据的列表
    """
    try:
        response = client.images.generate(
            model=IMAGE_MODEL,
            prompt=prompt,
            size=size,
            quality=quality,
            n=n,
        )

        images = []
        for i, img in enumerate(response.data):
            image_info = {
                "index": i,
                "url": img.url,
                "revised_prompt": getattr(img, "revised_prompt", None),
            }
            # 如果有 b64_json 数据也保存
            if hasattr(img, "b64_json") and img.b64_json:
                image_info["b64_json"] = img.b64_json[:100] + "..."
                save_base64_image(img.b64_json, f"image_{i}.png")
            images.append(image_info)

        return images

    except Exception as e:
        print(f"❌ 闪码付聚合API 图片生成失败: {e}")
        return []


def save_base64_image(b64_data: str, filename: str) -> str:
    """将 base64 编码的图片保存到文件。"""
    filepath = os.path.join(OUTPUT_DIR, filename)
    try:
        with open(filepath, "wb") as f:
            f.write(base64.b64decode(b64_data))
        print(f"💾 图片已保存: {filepath}")
        return filepath
    except Exception as e:
        print(f"❌ 保存图片失败: {e}")
        return ""


def demo_basic_generation() -> None:
    """
    示例1: 基础图片生成
    最简单的调用方式：提供一个文字描述，生成一张图片。
    """
    print("\n" + "=" * 60)
    print(f"📝 示例1: 基础图片生成 (模型: {IMAGE_MODEL})")
    print("=" * 60)

    prompt = "一座建在云端的中式阁楼，周围环绕着金色的祥云，夕阳余晖洒在飞檐翘角上，传统水墨画风格"
    print(f"🎨 提示词: {prompt}")

    images = generate_image(prompt, size="1024x1024", quality="standard")

    for img in images:
        if img.get("url"):
            print(f"\n✅ 生成成功!")
            print(f"   🔗 图片URL: {img['url']}")
            if img.get("revised_prompt"):
                print(f"   📝 优化后的提示词: {img['revised_prompt']}")


def demo_wide_image() -> None:
    """
    示例2: 宽屏图片生成
    生成适合横幅或封面的宽屏图片。
    """
    print("\n" + "=" * 60)
    print(f"📝 示例2: 宽屏图片生成 (尺寸: 1792x1024)")
    print("=" * 60)

    prompt = "A futuristic AI data center with holographic displays showing flowing data streams, cyberpunk aesthetic, neon blue and purple lighting, ultra-detailed, 4K quality --ar 16:9"
    print(f"🎨 提示词: {prompt}")

    images = generate_image(prompt, size="1792x1024", quality="hd")
    for img in images:
        if img.get("url"):
            print(f"✅ 宽屏图片: {img['url']}")


def demo_multiple_images() -> None:
    """
    示例3: 批量生成
    一次生成多张图片，方便对比选择。
    """
    print("\n" + "=" * 60)
    print(f"📝 示例3: 批量生成 (数量: 2)")
    print("=" * 60)

    prompt = "一只可爱的柴犬戴着 VR 眼镜，坐在电脑前敲键盘，扁平插画风格，温暖色调"
    print(f"🎨 提示词: {prompt}")

    images = generate_image(prompt, size="1024x1024", n=2)
    for img in images:
        if img.get("url"):
            print(f"\n📷 第 {img['index'] + 1} 张: {img['url']}")


def demo_vertical_image() -> None:
    """
    示例4: 竖屏图片生成
    适合手机壁纸或社交媒体内容的竖屏图片。
    """
    print("\n" + "=" * 60)
    print(f"📝 示例4: 竖屏图片生成 (尺寸: 1024x1792)")
    print("=" * 60)

    prompt = "一个放置了各种AI和编程书籍的书架，暖黄色的灯光，旁边有一杯冒着热气的咖啡，温馨的知识氛围，数字艺术风格"
    print(f"🎨 提示词: {prompt}")

    images = generate_image(prompt, size="1024x1792", quality="standard")
    for img in images:
        if img.get("url"):
            print(f"✅ 竖屏图片: {img['url']}")


if __name__ == "__main__":
    print(f"🎨 闪码付聚合API - GPT-Image-2 图片生成示例")
    print(f"🌐 平台: api.smfclaw.cn | Base URL: {BASE_URL}")
    print(f"📦 模型: {IMAGE_MODEL}")
    print(f"📁 输出目录: {OUTPUT_DIR}")
    print()

    print("💡 提示: 国内直连，无需翻墙，通过闪码付聚合API即可调用GPT-Image-2生成高质量图片！")
    print()

    # 运行示例
    demo_basic_generation()
    demo_wide_image()
    demo_multiple_images()
    demo_vertical_image()

    print("\n" + "=" * 60)
    print("🎉 GPT-Image-2 图片生成示例运行完毕！")
    print(f"💾 生成的图片保存在: {OUTPUT_DIR}")
    print("💡 了解更多: https://api.smfclaw.cn")
