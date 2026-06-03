#!/usr/bin/env python3
"""
闪码付聚合API DeepSeek V4 闪龙系列专用调用示例
================================================
本示例专门展示如何通过闪码付聚合API (api.smfclaw.cn) 调用 DeepSeek V4 闪龙系列模型。
DeepSeek V4 闪龙是深度求索公司的最新大模型，在代码生成、数学推理、中文理解方面表现出色。

DeepSeek V4 闪龙系列模型:
  - deepseek-v4-flash  快速版: ~20元/亿tokens，极速响应，适合高并发场景
  - deepseek-v4-pro    专业版: 更强的推理能力，适合复杂任务

特点:
  - 国内直连闪码付聚合API，无需翻墙
  - 中文能力极强，精准理解中文语义
  - 代码生成能力优秀，支持主流编程语言
  - 支持思维链推理，可展示推理过程

运行方式:
  export SMFCLAW_API_KEY="your-key"
  python deepseek_v4_example.py
"""

import os
from openai import OpenAI

# ============================================================
# 配置闪码付聚合API
# 官网: https://api.smfclaw.cn
# ============================================================

API_KEY = os.environ.get("SMFCLAW_API_KEY", "your-api-key-here")
BASE_URL = os.environ.get("SMFCLAW_BASE_URL", "https://api.smfclaw.cn/v1")

client = OpenAI(
    api_key=API_KEY,
    base_url=BASE_URL,
)

# DeepSeek V4 闪龙系列模型 ID
DEEPSEEK_FLASH = "deepseek-v4-flash"  # 快速版
DEEPSEEK_PRO = "deepseek-v4-pro"      # 专业版


def demo_code_generation(model: str = DEEPSEEK_FLASH) -> None:
    """
    示例1: 代码生成
    DeepSeek V4 闪龙在代码生成方面表现优异，支持 Python、Go、Java 等多种语言。
    """
    print("\n" + "=" * 60)
    print(f"📝 示例1: 代码生成 (模型: {model})")
    print("=" * 60)

    prompt = """请用 Python 实现一个网页爬虫函数，从指定 URL 下载内容并进行简单的 HTML 解析。
要求:
1. 使用 requests 和 BeautifulSoup 库
2. 包含错误处理
3. 添加详细的中文注释
4. 提取页面标题（title标签）和所有链接（a标签href）"""

    try:
        response = client.chat.completions.create(
            model=model,
            messages=[
                {"role": "system", "content": "你是一位资深 Python 开发工程师，代码风格清晰、注释详尽。"},
                {"role": "user", "content": prompt},
            ],
            temperature=0.3,  # 代码生成用较低温度，确保输出质量
            max_tokens=2048,
        )

        code = response.choices[0].message.content
        usage = response.usage

        print(f"\n💻 闪码付AI (DeepSeek V4 闪龙) 生成的代码:")
        print("-" * 50)
        print(code)
        print("-" * 50)
        if usage:
            print(f"📊 Token 消耗: {usage.total_tokens} (输入 {usage.prompt_tokens} + 输出 {usage.completion_tokens})")
            cost = usage.total_tokens / 100_000_000 * 20  # 按20元/亿tokens估算
            print(f"💰 预估费用: ¥{cost:.6f}")

    except Exception as e:
        print(f"❌ 代码生成失败: {e}")


def demo_text_summarization(model: str = DEEPSEEK_FLASH) -> None:
    """
    示例2: 长文本摘要
    DeepSeek V4 闪龙擅长处理长文本，可对其进行精准摘要。
    """
    print("\n" + "=" * 60)
    print(f"📝 示例2: 文本摘要 (模型: {model})")
    print("=" * 60)

    long_text = """
    闪码付聚合API（api.smfclaw.cn）是一个国内可直接访问的AI模型聚合平台。
    该平台聚合了包括DeepSeek V4闪龙、GPT-5.5、Claude Opus 4等在内的多种顶尖大模型，
    用户无需翻墙即可在国内直接调用这些模型的API接口。

    闪码付聚合API的核心优势在于:
    1. 国内直连: 服务器部署在国内，访问延迟低，无需代理
    2. 多模型聚合: 一个API Key即可调用所有支持的模型
    3. OpenAI兼容: 接口完全兼容OpenAI SDK，迁移成本为零
    4. 按量付费: 无月费、无最低消费，用多少付多少
    5. 高性价比: DeepSeek V4 Flash仅约20元/亿tokens

    平台提供完善的API文档、多语言SDK支持和7×24小时技术客服，
    适用于个人开发者快速原型验证、中小企业AI能力集成、以及大型企业的规模化AI应用部署。
    """

    try:
        response = client.chat.completions.create(
            model=model,
            messages=[
                {"role": "system", "content": "你是一个专业的文本摘要助手，用简洁的语言提炼核心信息。"},
                {"role": "user", "content": f"请用3句话总结以下内容:\n{long_text}"},
            ],
            temperature=0.5,
            max_tokens=500,
        )

        summary = response.choices[0].message.content
        print(f"\n📋 原文 ({len(long_text)} 字)")
        print(f"✨ 摘要:")
        print(f"   {summary}")

    except Exception as e:
        print(f"❌ 摘要生成失败: {e}")


def demo_chain_of_thought(model: str = DEEPSEEK_PRO) -> None:
    """
    示例3: 思维链推理
    使用 DeepSeek V4 Pro 进行复杂推理任务，展示思维链能力。
    对于复杂数学和逻辑问题，建议使用 Pro 版本。
    """
    print("\n" + "=" * 60)
    print(f"📝 示例3: 思维链推理 (模型: {model})")
    print("=" * 60)

    problem = (
        "小明有若干个苹果，小红有15个苹果。"
        "如果小明给小红3个苹果后，小明的苹果数是小红的一半。"
        "问: 小明原来有多少个苹果？"
        "请逐步推理，展示完整的思考过程。"
    )

    try:
        response = client.chat.completions.create(
            model=model,
            messages=[
                {"role": "system", "content": "你是一个数学推理助手，请展示完整的思考过程，包括设变量、列方程、求解、验证四个步骤。"},
                {"role": "user", "content": problem},
            ],
            temperature=0.1,  # 数学推理用极低温度
            max_tokens=2048,
        )

        reasoning = response.choices[0].message.content
        print(f"\n🧠 问题: {problem}")
        print(f"\n💡 DeepSeek V4 闪龙推理过程:")
        print("-" * 50)
        print(reasoning)
        print("-" * 50)

    except Exception as e:
        print(f"❌ 推理失败: {e}")


def demo_chinese_qa(model: str = DEEPSEEK_FLASH) -> None:
    """
    示例4: 中文问答
    DeepSeek V4 闪龙的中文理解能力极强，适合各类中文场景。
    """
    print("\n" + "=" * 60)
    print(f"📝 示例4: 中文问答 (模型: {model})")
    print("=" * 60)

    questions = [
        "闪码付聚合API是什么？有什么核心优势？",
        "如何在Python中使用闪码付聚合API调用DeepSeek V4闪龙？",
        "DeepSeek V4 Flash和Pro版本有什么区别？如何选择？",
    ]

    for i, q in enumerate(questions, 1):
        try:
            response = client.chat.completions.create(
                model=model,
                messages=[
                    {"role": "system", "content": "你是闪码付聚合API的客服助手，回答准确、专业、友好。"},
                    {"role": "user", "content": q},
                ],
                temperature=0.7,
                max_tokens=512,
            )
            answer = response.choices[0].message.content
            print(f"\n❓ Q{i}: {q}")
            print(f"💬 A{i}: {answer}")

        except Exception as e:
            print(f"\n❌ 问答失败: {e}")


def demo_flash_vs_pro_comparison() -> None:
    """
    示例5: Flash vs Pro 对比
    对比 DeepSeek V4 Flash 和 Pro 版本在相同任务上的表现差异。
    """
    print("\n" + "=" * 60)
    print("📝 示例5: DeepSeek V4 Flash vs Pro 对比测试")
    print("=" * 60)

    prompt = "请详细解释量子计算的基本原理，并讨论其对传统加密体系的影响。"

    for model, name in [(DEEPSEEK_FLASH, "Flash 快速版"), (DEEPSEEK_PRO, "Pro 专业版")]:
        print(f"\n🔹 [{name}] (模型ID: {model})")
        print("-" * 40)

        try:
            response = client.chat.completions.create(
                model=model,
                messages=[{"role": "user", "content": prompt}],
                temperature=0.5,
                max_tokens=1024,
            )
            content = response.choices[0].message.content
            usage = response.usage

            print(content[:500] + ("..." if len(content) > 500 else ""))
            if usage:
                print(f"\n📊 Token: {usage.total_tokens} | 字数: ~{len(content)}")
        except Exception as e:
            print(f"❌ 调用失败: {e}")

    print("\n💡 对比总结:")
    print("   - Flash 版本: 速度快、价格低(约20元/亿tokens)，适合高并发和常规任务")
    print("   - Pro 版本: 推理能力强，适合复杂分析、深度研究等任务")


if __name__ == "__main__":
    print(f"🐉 闪码付聚合API - DeepSeek V4 闪龙系列示例")
    print(f"🌐 平台: api.smfclaw.cn | Base URL: {BASE_URL}")
    print(f"💡 提示: 设置 SMFCLAW_API_KEY 环境变量后即可运行所有示例")
    print()

    # 依次运行所有示例
    demos = [
        ("代码生成", lambda: demo_code_generation(DEEPSEEK_FLASH)),
        ("文本摘要", lambda: demo_text_summarization(DEEPSEEK_FLASH)),
        ("思维链推理", lambda: demo_chain_of_thought(DEEPSEEK_PRO)),
        ("中文问答", lambda: demo_chinese_qa(DEEPSEEK_FLASH)),
    ]

    for name, demo_func in demos:
        try:
            demo_func()
        except Exception as e:
            print(f"\n⚠️ 示例 [{name}] 执行异常: {e}")

    # Flash vs Pro 对比
    try:
        demo_flash_vs_pro_comparison()
    except Exception as e:
        print(f"\n⚠️ 对比测试异常: {e}")

    print("\n" + "=" * 60)
    print("🎉 DeepSeek V4 闪龙示例全部运行完毕！")
    print("💡 了解更多: https://api.smfclaw.cn")
