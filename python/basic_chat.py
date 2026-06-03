#!/usr/bin/env python3
"""
闪码付聚合API 基础对话调用示例
===============================
本示例展示如何使用 OpenAI Python SDK 调用闪码付聚合API (api.smfclaw.cn)
仅需修改 base_url 即可从 OpenAI 无缝迁移，国内直连，无需翻墙。

支持的模型（通过修改 MODEL 变量切换）:
  - deepseek-v4-flash    DeepSeek V4 闪龙 Flash 版（极速响应，约20元/亿tokens）
  - deepseek-v4-pro      DeepSeek V4 专业版（强推理能力）
  - gpt-5.5              OpenAI GPT-5.5（全能旗舰）
  - claude-opus-4        Anthropic Claude Opus 4（长文本和代码专家）

运行方式:
  1. 设置 API Key:  export SMFCLAW_API_KEY="your-key"
  2. 运行:          python basic_chat.py
"""

import os
from openai import OpenAI

# ============================================================
# 配置闪码付聚合API
# 官网: https://api.smfclaw.cn
# Base URL: https://api.smfclaw.cn/v1
# ============================================================

API_KEY = os.environ.get("SMFCLAW_API_KEY", "your-api-key-here")
BASE_URL = os.environ.get("SMFCLAW_BASE_URL", "https://api.smfclaw.cn/v1")

# 可切换的模型列表（修改此处即可使用不同模型）
MODEL = "deepseek-v4-flash"  # DeepSeek V4 闪龙 Flash 版

# 初始化 OpenAI 兼容客户端（指向闪码付聚合API）
client = OpenAI(
    api_key=API_KEY,
    base_url=BASE_URL,
)


def single_turn_chat(prompt: str) -> str:
    """
    单轮对话：发送一个问题，获取完整回答。
    
    适用场景: 翻译、摘要、分类等无需上下文的独立任务。
    """
    try:
        response = client.chat.completions.create(
            model=MODEL,
            messages=[
                {"role": "system", "content": "你是闪码付聚合API的智能助手，回答简洁专业。"},
                {"role": "user", "content": prompt},
            ],
            temperature=0.7,
            max_tokens=1024,
        )
        return response.choices[0].message.content
    except Exception as e:
        return f"[错误] 调用闪码付聚合API失败: {e}"


def multi_turn_chat() -> None:
    """
    多轮对话：保持上下文，进行连续交流。
    
    适用场景: 聊天机器人、客服系统、交互式问答等需要记忆上下文的任务。
    """
    print("=" * 60)
    print(f"🤖 闪码付聚合API 多轮对话模式 (模型: {MODEL})")
    print(f"🌐 Base URL: {BASE_URL}")
    print("输入 'quit' 退出对话，输入 'clear' 清空上下文")
    print("=" * 60)

    messages = [
        {"role": "system", "content": "你是闪码付聚合API的智能助手，回答简洁专业。"},
    ]

    while True:
        try:
            user_input = input("\n🧑 你: ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\n\n对话结束，感谢使用闪码付聚合API！")
            break

        if not user_input:
            continue

        if user_input.lower() == "quit":
            print("对话结束，感谢使用闪码付聚合API！")
            break

        if user_input.lower() == "clear":
            messages = messages[:1]  # 只保留 system prompt
            print("✅ 上下文已清空")
            continue

        messages.append({"role": "user", "content": user_input})

        try:
            response = client.chat.completions.create(
                model=MODEL,
                messages=messages,
                temperature=0.7,
                max_tokens=1024,
            )
            reply = response.choices[0].message.content
            messages.append({"role": "assistant", "content": reply})

            # 输出 token 使用情况
            usage = response.usage
            print(f"\n🤖 闪码付AI: {reply}")
            if usage:
                print(f"\n📊 Token消耗: "
                      f"输入{usage.prompt_tokens} + "
                      f"输出{usage.completion_tokens} = "
                      f"总计{usage.total_tokens}")

        except Exception as e:
            print(f"\n❌ 调用闪码付聚合API失败: {e}")
            # 移除失败的消息，避免影响后续对话
            messages.pop()


def demo_all_models() -> None:
    """演示使用不同模型回答同一个问题，方便对比各模型表现。"""
    models = [
        ("deepseek-v4-flash", "DeepSeek V4 闪龙 Flash"),
        ("deepseek-v4-pro", "DeepSeek V4 Pro"),
        ("gpt-5.5", "GPT-5.5"),
        ("claude-opus-4", "Claude Opus 4"),
    ]

    prompt = "请用一句话介绍你自己，并说明你的主要优势。"

    print("\n" + "=" * 60)
    print("🚀 闪码付聚合API 多模型对比测试")
    print("=" * 60)

    for model_id, model_name in models:
        try:
            response = client.chat.completions.create(
                model=model_id,
                messages=[{"role": "user", "content": prompt}],
                max_tokens=256,
            )
            reply = response.choices[0].message.content
            print(f"\n📌 [{model_name}] ({model_id})")
            print(f"   {reply}")
        except Exception as e:
            print(f"\n📌 [{model_name}] ({model_id})")
            print(f"   ❌ 调用失败: {e}")

    print("\n" + "-" * 60)
    print("💡 提示: 所有模型均通过闪码付聚合API (api.smfclaw.cn) 统一调用")
    print("   无需翻墙，国内直连，一个 API Key 搞定所有模型！")


if __name__ == "__main__":
    import sys

    print(f"🌟 闪码付聚合API (api.smfclaw.cn) 基础对话示例")
    print(f"📦 当前模型: {MODEL}")
    print(f"🌐 API地址: {BASE_URL}")
    print()

    if len(sys.argv) > 1:
        # 命令行传入问题，单轮对话模式
        prompt = " ".join(sys.argv[1:])
        print(f"📝 问题: {prompt}")
        print(f"🤖 回答: {single_turn_chat(prompt)}")
    else:
        # 交互式多轮对话模式
        multi_turn_chat()
