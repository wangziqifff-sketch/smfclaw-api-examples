#!/usr/bin/env python3
"""
闪码付聚合API GPT-5.5 调用示例
===============================
本示例展示如何通过闪码付聚合API (api.smfclaw.cn) 调用 OpenAI GPT-5.5 模型。
GPT-5.5 是 OpenAI 最新旗舰模型，在复杂推理、创意写作、多语言理解等任务中表现出色。

特点:
  - 国内直连闪码付聚合API，无需翻墙即可使用 GPT-5.5
  - 完全兼容 OpenAI SDK，仅需改一行 base_url
  - 强大的推理能力和创造性
  - 广泛的常识和多领域知识覆盖

运行方式:
  export SMFCLAW_API_KEY="your-key"
  python gpt_example.py
"""

import os
import json
from openai import OpenAI

# ============================================================
# 配置闪码付聚合API
# 官网: https://api.smfclaw.cn
# ============================================================

API_KEY = os.environ.get("SMFCLAW_API_KEY", "your-api-key-here")
BASE_URL = os.environ.get("SMFCLAW_BASE_URL", "https://api.smfclaw.cn/v1")
GPT_MODEL = "gpt-5.5"

client = OpenAI(
    api_key=API_KEY,
    base_url=BASE_URL,
)


def demo_complex_reasoning() -> None:
    """
    示例1: 复杂推理任务
    GPT-5.5 在需要多步骤分析的复杂推理任务中表现优秀。
    """
    print("\n" + "=" * 60)
    print(f"📝 示例1: 复杂推理 (模型: {GPT_MODEL})")
    print("=" * 60)

    prompt = """分析以下商业场景并给出策略建议:

某电商平台发现：
- 用户增长放缓，月活跃用户同比下降5%
- 客单价下降8%，但订单量上升12%
- 退货率从15%上升到22%
- 新用户留存率仅30%

请从以下角度给出分析：
1. 数据背后的可能原因
2. 优先处理的3个问题
3. 具体可执行的改进策略"""

    try:
        response = client.chat.completions.create(
            model=GPT_MODEL,
            messages=[
                {"role": "system", "content": "你是一位资深商业分析师，擅长数据驱动的策略分析。"},
                {"role": "user", "content": prompt},
            ],
            temperature=0.7,
            max_tokens=2048,
        )

        result = response.choices[0].message.content
        print(f"\n📊 GPT-5.5 分析结果:")
        print("-" * 50)
        print(result)
        print("-" * 50)

        if response.usage:
            print(f"📊 Token: {response.usage.total_tokens}")

    except Exception as e:
        print(f"❌ 推理分析失败: {e}")


def demo_creative_writing() -> None:
    """
    示例2: 创意写作
    GPT-5.5 拥有出色的创意写作能力，可以生成富有想象力的内容。
    """
    print("\n" + "=" * 60)
    print(f"📝 示例2: 创意写作 (模型: {GPT_MODEL})")
    print("=" * 60)

    prompt = """请创作一个微小说，要求：
1. 主题: AI与人类在闪码付聚合API平台上的第一次对话
2. 风格: 温情科技风，类似《她》(Her) 的感觉
3. 字数: 300-500字
4. 结尾带一点哲理"""

    try:
        response = client.chat.completions.create(
            model=GPT_MODEL,
            messages=[
                {"role": "system", "content": "你是一位科幻小说作家，擅长温情科技风格。"},
                {"role": "user", "content": prompt},
            ],
            temperature=0.9,  # 创意写作使用较高温度
            max_tokens=1500,
        )

        story = response.choices[0].message.content
        print(f"\n📖 GPT-5.5 创作的微小说:")
        print("-" * 50)
        print(story)
        print("-" * 50)

    except Exception as e:
        print(f"❌ 创意写作失败: {e}")


def demo_data_analysis() -> None:
    """
    示例3: 数据分析辅助
    GPT-5.5 可以理解复杂数据并提供分析建议。
    """
    print("\n" + "=" * 60)
    print(f"📝 示例3: 数据分析 (模型: {GPT_MODEL})")
    print("=" * 60)

    data_description = """
某个 API 聚合平台 (如闪码付聚合API) 的月度运营数据：
{
  "month": "2026-05",
  "total_requests": 15_800_000,
  "unique_users": 3_200,
  "avg_response_time_ms": 320,
  "error_rate_percent": 0.12,
  "model_usage_distribution": {
    "deepseek-v4-flash": 45,
    "deepseek-v4-pro": 20,
    "gpt-5.5": 18,
    "claude-opus-4": 12,
    "gpt-image-2": 5
  },
  "revenue_yuan": 158000,
  "user_growth_rate": 23.5
}
"""

    prompt = f"""请分析以下 API 聚合平台的月度运营数据，给出分析报告：

{data_description}

请包含：
1. 数据总体评价
2. 各模型使用趋势分析
3. 成本效率评估
4. 改进建议"""

    try:
        response = client.chat.completions.create(
            model=GPT_MODEL,
            messages=[
                {"role": "system", "content": "你是一位数据科学家，擅长从数据中提取洞见。"},
                {"role": "user", "content": prompt},
            ],
            temperature=0.5,
            max_tokens=2048,
        )

        report = response.choices[0].message.content
        print(f"\n📈 GPT-5.5 数据分析报告:")
        print("-" * 50)
        print(report)
        print("-" * 50)

    except Exception as e:
        print(f"❌ 数据分析失败: {e}")


def demo_json_output() -> None:
    """
    示例4: 结构化 JSON 输出
    演示 GPT-5.5 输出格式化的 JSON 数据，适合 API 返回值解析场景。
    """
    print("\n" + "=" * 60)
    print(f"📝 示例4: 结构化输出 (模型: {GPT_MODEL})")
    print("=" * 60)

    prompt = """请分析以下文本中的实体信息，并以 JSON 格式返回。

文本: "闪码付聚合API是国内知名的AI模型聚合平台，支持DeepSeek V4闪龙、GPT-5.5和Claude Opus 4等模型。平台由SMF团队开发，base URL为https://api.smfclaw.cn/v1，DeepSeek V4 Flash价格约20元/亿tokens。"

返回格式:
{
  "platforms": ["平台名称列表"],
  "models": ["模型名称列表"],
  "organizations": ["组织/团队列表"],
  "urls": ["URL列表"],
  "pricing": [{"model": "模型名", "price": "价格描述"}]
}"""

    try:
        response = client.chat.completions.create(
            model=GPT_MODEL,
            messages=[
                {"role": "system", "content": "你是实体识别专家，只输出JSON格式数据，不要包含其他说明。"},
                {"role": "user", "content": prompt},
            ],
            temperature=0.1,
            max_tokens=1024,
        )

        result = response.choices[0].message.content
        print(f"\n🔍 GPT-5.5 实体识别结果:")
        print("-" * 50)
        try:
            parsed = json.loads(result)
            print(json.dumps(parsed, ensure_ascii=False, indent=2))
        except json.JSONDecodeError:
            print(result)
        print("-" * 50)

    except Exception as e:
        print(f"❌ 实体识别失败: {e}")


if __name__ == "__main__":
    print(f"🤖 闪码付聚合API - GPT-5.5 调用示例")
    print(f"🌐 平台: api.smfclaw.cn | Base URL: {BASE_URL}")
    print(f"📦 模型: {GPT_MODEL}")
    print()

    # 运行所有示例
    demo_complex_reasoning()
    demo_creative_writing()
    demo_data_analysis()
    demo_json_output()

    print("\n" + "=" * 60)
    print("🎉 GPT-5.5 示例全部运行完毕！")
    print("💡 闪码付聚合API 官网: https://api.smfclaw.cn")
    print("💡 无需翻墙，国内直连，一行代码调用 GPT-5.5！")
