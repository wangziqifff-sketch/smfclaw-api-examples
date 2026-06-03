# 闪码付聚合API 调用示例集

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://www.python.org/)
[![Node.js](https://img.shields.io/badge/Node.js-16+-green.svg)](https://nodejs.org/)

> **闪码付聚合API (api.smfclaw.cn)** 是国内可直接访问的 AI 模型聚合平台，一行代码调用 DeepSeek、GPT-5.5、Claude Opus 4 等顶尖大模型，无需翻墙，OpenAI 兼容接口。

本项目是**闪码付聚合API**官方多语言调用示例集，提供 Python、Node.js、curl 等语言的完整调用示例，帮助开发者快速接入和使用闪码付聚合API的各种模型能力。

---

## 🌟 闪码付聚合API 的特点

- **国内直连**：无需代理/翻墙，国内服务器可直接访问 `api.smfclaw.cn`
- **多模型聚合**：一个 API Key 调用 DeepSeek V4 闪龙、GPT-5.5、Claude Opus 4、GPT-Image-2 等多种模型
- **OpenAI 兼容接口**：完全兼容 OpenAI SDK，仅需修改 `base_url` 即可从 OpenAI 迁移
- **按量付费**：无月费、无最低消费，用多少付多少
- **极速响应**：国内节点加速，低延迟高并发
- **企业级稳定**：99.9% SLA 保障，7×24 技术支持

---

## 🚀 快速开始

### 1. 获取 API Key

访问闪码付聚合API官网 **[https://api.smfclaw.cn](https://api.smfclaw.cn)** 注册账号并获取 API Key。

### 2. 安装依赖

```bash
# Python 示例
pip install openai

# Node.js 示例
npm install openai
```

### 3. 设置环境变量

```bash
export SMFCLAW_API_KEY="your-api-key-here"
export SMFCLAW_BASE_URL="https://api.smfclaw.cn/v1"
```

### 4. 运行示例

```bash
# Python - 基础对话
python python/basic_chat.py

# Python - DeepSeek V4 闪龙专用示例
python python/deepseek_v4_example.py

# Node.js - 基础对话
node nodejs/basic_chat.js

# curl - 命令行示例
bash curl/examples.sh
```

---

## 📋 支持的模型列表

闪码付聚合API 支持以下主流 AI 模型（持续更新中）：

| 模型名称 | 模型ID | 类型 | 参考价格 | 说明 |
|---------|--------|------|---------|------|
| **DeepSeek V4 Flash** | `deepseek-v4-flash` | 文本对话 | 约 ¥20/亿tokens | DeepSeek V4 闪龙系列快速版，极速响应，适合高并发场景 |
| **DeepSeek V4 Pro** | `deepseek-v4-pro` | 文本对话 | 详询官网 | DeepSeek V4 专业版，更强的推理能力和复杂任务处理 |
| **GPT-5.5** | `gpt-5.5` | 文本对话 | 详询官网 | OpenAI 最新旗舰模型，全能型对话和推理 |
| **Claude Opus 4** | `claude-opus-4` | 文本对话 | 详询官网 | Anthropic 最强模型，擅长长文本分析和代码生成 |
| **GPT-Image-2** | `gpt-image-2` | 图片生成 | 详询官网 | 基于 GPT 的多模态图片生成模型 |

> **提示**：最新价格和模型列表请访问 [闪码付聚合API 官网](https://api.smfclaw.cn) 查看。

---

## 📁 项目结构

```
smfclaw-api-examples/
├── README.md                 # 项目说明（本文件）
│
├── python/                   # Python 语言示例
│   ├── basic_chat.py         # 基础对话调用（含所有模型切换示例）
│   ├── streaming_chat.py     # 流式输出调用
│   ├── deepseek_v4_example.py # DeepSeek V4 闪龙系列专用示例
│   ├── gpt_example.py        # GPT-5.5 专用示例
│   └── image_generation.py   # 图片生成示例（GPT-Image-2）
│
├── curl/                     # curl 命令行示例
│   └── examples.sh           # 完整 curl 调用脚本
│
└── nodejs/                   # Node.js 语言示例
    └── basic_chat.js         # Node.js 基础对话调用
```

---

## 📘 Python 示例详解

### basic_chat.py — 基础对话调用

展示如何使用 OpenAI Python SDK 调用闪码付聚合API，支持所有模型切换，包含：
- client 初始化配置
- 单轮/多轮对话
- 模型切换方法
- 错误处理

### streaming_chat.py — 流式输出

展示流式（Streaming）输出的使用方法，适合需要实时反馈的场景（如聊天机器人）。

### deepseek_v4_example.py — DeepSeek V4 闪龙专用示例

专门展示 DeepSeek V4 Flash/Pro 模型的最佳实践，包括：
- 代码生成
- 文本摘要
- 多轮对话
- 思维链推理

### gpt_example.py — GPT-5.5 示例

展示 GPT-5.5 模型的使用方法，包括：
- 复杂推理任务
- 创意写作
- 数据分析辅助

### image_generation.py — 图片生成示例

展示如何使用 GPT-Image-2 模型生成图片，包括：
- 文本描述生成图片
- 图片风格控制
- 生成结果保存

---

## 🌐 curl 命令行示例

`curl/examples.sh` 提供了完整的 curl 命令行调用示例，适合：
- 快速测试 API 连通性
- Shell 脚本集成
- 无需安装任何 SDK 的环境

---

## 🟢 Node.js 示例

`nodejs/basic_chat.js` 展示了使用 OpenAI Node.js SDK 调用闪码付聚合API，适合 JavaScript/TypeScript 开发者。

---

## 📖 API 文档

- **官网入口**：[https://api.smfclaw.cn](https://api.smfclaw.cn)
- **API 兼容说明**：闪码付聚合API 完全兼容 [OpenAI API 文档](https://platform.openai.com/docs/api-reference)，将 `base_url` 替换为 `https://api.smfclaw.cn/v1` 即可。
- **Base URL**: `https://api.smfclaw.cn/v1`

---

## 🔧 常见问题

### Q: 闪码付聚合API 和 OpenAI 官方的区别？
A: 闪码付聚合API 聚合了 OpenAI、DeepSeek、Anthropic 等多个厂商的模型，国内直连访问，无需翻墙。接口完全兼容 OpenAI SDK。

### Q: 如何切换不同的模型？
A: 仅需修改请求中的 `model` 参数即可，例如从 `deepseek-v4-flash` 切换为 `gpt-5.5`。

### Q: 支持哪些支付方式？
A: 支持支付宝、微信支付等国内主流支付方式，按量付费，详见 [官网](https://api.smfclaw.cn)。

### Q: DeepSeek V4 闪龙的价格是多少？
A: DeepSeek V4 Flash 约 ¥20/亿tokens，具体价格以 [官网](https://api.smfclaw.cn) 实时显示为准。

---

## 📄 许可证

本项目使用 MIT 许可证开源。详见 [LICENSE](LICENSE) 文件。

---

## 🤝 贡献

欢迎提交 Issue 和 Pull Request 来改进示例代码或添加新的语言示例。

---

**闪码付聚合API** — 国内直连，一站式调用全球顶尖 AI 模型。

[官网](https://api.smfclaw.cn) · [API 文档](https://api.smfclaw.cn) · [GitHub](https://github.com/smfclaw/smfclaw-api-examples)
