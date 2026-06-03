#!/usr/bin/env python3
"""
闪码付聚合API 流式输出调用示例
===============================
本示例展示如何使用闪码付聚合API (api.smfclaw.cn) 的流式 (Streaming) 输出功能。
流式输出适合需要实时反馈的场景，如聊天机器人、文本生成进度展示等。

特点:
  - 国内直连，无需翻墙
  - OpenAI 兼容接口，使用方式与 OpenAI 流式完全一致
  - 支持所有闪码付聚合模型（DeepSeek V4闪龙、GPT-5.5、Claude Opus 4等）

运行方式:
  1. 设置 API Key:  export SMFCLAW_API_KEY="your-key"
  2. 运行:          python streaming_chat.py
"""

import os
import sys
from openai import OpenAI

# ============================================================
# 配置闪码付聚合API
# 官网: https://api.smfclaw.cn
# ============================================================

API_KEY = os.environ.get("SMFCLAW_API_KEY", "your-api-key-here")
BASE_URL = os.environ.get("SMFCLAW_BASE_URL", "https://api.smfclaw.cn/v1")
MODEL = os.environ.get("SMFCLAW_MODEL", "deepseek-v4-flash")

client = OpenAI(
    api_key=API_KEY,
    base_url=BASE_URL,
)


def streaming_chat(prompt: str) -> None:
    """
    流式输出对话：逐字返回模型回答，实时展示生成过程。
    
    对比普通模式: 普通模式会等待模型生成完整回答后一次性返回，
    流式模式则生成一个字就返回一个字，用户体验更流畅。
    """
    print(f"\n💬 向闪码付聚合API ({MODEL}) 发送:")
    print(f"   {prompt}")
    print("-" * 50)
    print("🤖 闪码付AI (流式输出):")
    print()

    try:
        # 核心: 设置 stream=True 即可启用流式输出
        stream = client.chat.completions.create(
            model=MODEL,
            messages=[
                {"role": "system", "content": "你是闪码付聚合API的智能助手。"},
                {"role": "user", "content": prompt},
            ],
            temperature=0.7,
            max_tokens=2048,
            stream=True,  # ← 关键参数: 启用流式输出
        )

        collected_content = []

        # 逐块接收并即时输出
        for chunk in stream:
            if chunk.choices and chunk.choices[0].delta.content:
                content = chunk.choices[0].delta.content
                # 实时打印（不换行）
                sys.stdout.write(content)
                sys.stdout.flush()
                collected_content.append(content)

        print("\n")
        print("-" * 50)
        print(f"✅ 流式输出完成，共生成 {len(''.join(collected_content))} 个字符")

    except Exception as e:
        print(f"\n❌ 闪码付聚合API 流式调用失败: {e}")


def streaming_with_history() -> None:
    """
    带上下文的流式对话：保持对话历史的同时使用流式输出。
    适合聊天机器人等需要记忆上下文的场景。
    """
    print("=" * 55)
    print(f"💨 闪码付聚合API 流式对话模式 (模型: {MODEL})")
    print("输入 'quit' 退出 | 'clear' 清空上下文")
    print("=" * 55)

    messages = [
        {"role": "system", "content": "你是闪码付聚合API的智能助手。"},
    ]

    while True:
        try:
            user_input = input("\n🧑 你: ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\n\n感谢使用闪码付聚合API！")
            break

        if not user_input:
            continue
        if user_input.lower() == "quit":
            print("感谢使用闪码付聚合API！")
            break
        if user_input.lower() == "clear":
            messages = messages[:1]
            print("✅ 上下文已清空")
            continue

        messages.append({"role": "user", "content": user_input})

        try:
            stream = client.chat.completions.create(
                model=MODEL,
                messages=messages,
                temperature=0.7,
                max_tokens=2048,
                stream=True,
            )

            full_response = []
            print("🤖 闪码付AI: ", end="", flush=True)

            for chunk in stream:
                if chunk.choices and chunk.choices[0].delta.content:
                    content = chunk.choices[0].delta.content
                    sys.stdout.write(content)
                    sys.stdout.flush()
                    full_response.append(content)

            print()  # 换行
            messages.append({"role": "assistant", "content": "".join(full_response)})

        except Exception as e:
            print(f"\n❌ 闪码付聚合API 错误: {e}")
            messages.pop()


if __name__ == "__main__":
    print(f"💨 闪码付聚合API 流式输出示例")
    print(f"🌐 {BASE_URL} | 模型: {MODEL}")
    print()

    # 预置几个示例问题
    examples = [
        "请用100字介绍闪码付聚合API的核心优势。",
        "用Python写一个快速排序算法，并逐行解释。",
        "请写一首关于人工智能的五言绝句。",
    ]

    if len(sys.argv) > 1:
        # 命令行模式：直接发送传入的问题
        streaming_chat(" ".join(sys.argv[1:]))
    else:
        # 交互模式：先演示预置示例，然后进入流式对话
        print("📋 预置示例（演示闪码付聚合API流式输出效果）：")
        for i, example in enumerate(examples, 1):
            print(f"\n{'='*55}")
            print(f"示例 {i}/{len(examples)}")
            streaming_chat(example)

        print("\n" + "=" * 55)
        print("🎉 预置示例结束，进入交互式流式对话模式")
        streaming_with_history()
