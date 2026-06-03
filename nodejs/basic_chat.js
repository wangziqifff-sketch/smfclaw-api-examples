/**
 * 闪码付聚合API Node.js 基础对话调用示例
 * ==========================================
 * 本示例展示如何使用 OpenAI Node.js SDK 调用闪码付聚合API (api.smfclaw.cn)
 * 仅需修改 baseURL 即可从 OpenAI 无缝迁移，国内直连，无需翻墙。
 *
 * 支持模型:
 *   - deepseek-v4-flash    DeepSeek V4 闪龙 Flash 版 (~¥20/亿tokens)
 *   - deepseek-v4-pro      DeepSeek V4 专业版
 *   - gpt-5.5              OpenAI GPT-5.5
 *   - claude-opus-4        Anthropic Claude Opus 4
 *   - gpt-image-2          图片生成模型
 *
 * 使用方式:
 *   1. 安装依赖: npm install openai
 *   2. 设置 Key:  export SMFCLAW_API_KEY="your-key"
 *   3. 运行:      node basic_chat.js
 */

import OpenAI from "openai";

// ============================================================
// 配置闪码付聚合API
// 官网: https://api.smfclaw.cn
// Base URL: https://api.smfclaw.cn/v1
// ============================================================

const API_KEY = process.env.SMFCLAW_API_KEY || "your-api-key-here";
const BASE_URL = process.env.SMFCLAW_BASE_URL || "https://api.smfclaw.cn/v1";
const MODEL = process.env.SMFCLAW_MODEL || "deepseek-v4-flash"; // 默认使用 DeepSeek V4 闪龙 Flash

// 初始化 OpenAI 兼容客户端（指向闪码付聚合API）
const client = new OpenAI({
  apiKey: API_KEY,
  baseURL: BASE_URL,
});

// ============================================================
// 辅助函数
// ============================================================

/**
 * 输出带颜色的分隔线
 */
function printHeader(title) {
  console.log("\n" + "=".repeat(55));
  console.log(`  ${title}`);
  console.log("=".repeat(55));
}

/**
 * 格式化 Token 使用信息
 */
function formatUsage(usage) {
  if (!usage) return "";
  return (
    `\n📊 Token消耗: 输入${usage.prompt_tokens} + ` +
    `输出${usage.completion_tokens} = 总计${usage.total_tokens}`
  );
}

// ============================================================
// 示例1: 单轮对话
// ============================================================
async function singleTurnChat(prompt) {
  printHeader("示例1: 单轮对话 (闪码付聚合API)");

  console.log(`📦 模型: ${MODEL}`);
  console.log(`📝 问题: ${prompt}\n`);

  try {
    const response = await client.chat.completions.create({
      model: MODEL,
      messages: [
        {
          role: "system",
          content: "你是闪码付聚合API的智能助手，回答简洁专业。",
        },
        { role: "user", content: prompt },
      ],
      temperature: 0.7,
      max_tokens: 1024,
    });

    const reply = response.choices[0].message.content;
    console.log(`🤖 闪码付AI: ${reply}`);
    console.log(
      formatUsage(response.usage)
    );
  } catch (error) {
    console.error("❌ 单轮对话失败:", error.message);
  }
}

// ============================================================
// 示例2: 流式输出
// ============================================================
async function streamingChat(prompt) {
  printHeader("示例2: 流式输出 (闪码付聚合API Streaming)");

  console.log(`📦 模型: ${MODEL}`);
  console.log(`📝 问题: ${prompt}\n`);
  console.log("🤖 闪码付AI (流式): ");

  try {
    const stream = await client.chat.completions.create({
      model: MODEL,
      messages: [
        {
          role: "system",
          content: "你是闪码付聚合API的智能助手。",
        },
        { role: "user", content: prompt },
      ],
      temperature: 0.7,
      max_tokens: 1024,
      stream: true, // 启用流式输出
    });

    // 逐块接收并实时输出
    for await (const chunk of stream) {
      const content = chunk.choices[0]?.delta?.content;
      if (content) {
        process.stdout.write(content);
      }
    }

    console.log("\n"); // 最后的换行
    console.log("✅ 流式输出完成");
  } catch (error) {
    console.error("\n❌ 流式调用失败:", error.message);
  }
}

// ============================================================
// 示例3: 多模型对比
// ============================================================
async function multiModelComparison() {
  printHeader("示例3: 多模型对比 (闪码付聚合API)");

  const models = [
    { id: "deepseek-v4-flash", name: "DeepSeek V4 闪龙 Flash", desc: "快速版，约¥20/亿tokens" },
    { id: "deepseek-v4-pro", name: "DeepSeek V4 Pro", desc: "专业版，强推理能力" },
    { id: "gpt-5.5", name: "GPT-5.5", desc: "OpenAI 旗舰模型" },
    { id: "claude-opus-4", name: "Claude Opus 4", desc: "长文本和代码专家" },
  ];

  const prompt = "请用一句话介绍你自己，并说明你的主要优势。";

  for (const { id, name, desc } of models) {
    console.log(`\n📌 [${name}] (${id}) - ${desc}`);

    try {
      const response = await client.chat.completions.create({
        model: id,
        messages: [{ role: "user", content: prompt }],
        max_tokens: 256,
      });

      const reply = response.choices[0].message.content;
      console.log(`   ${reply}`);
    } catch (error) {
      console.log(`   ❌ 调用失败: ${error.message}`);
    }
  }

  console.log("\n" + "-".repeat(55));
  console.log("💡 所有模型均通过闪码付聚合API (api.smfclaw.cn) 统一调用");
  console.log("   无需翻墙，国内直连，一个 API Key 搞定所有模型！");
}

// ============================================================
// 示例4: DeepSeek V4 闪龙代码生成
// ============================================================
async function deepseekCodeGeneration() {
  printHeader("示例4: DeepSeek V4 闪龙代码生成 (闪码付聚合API)");

  const prompt = "请用 JavaScript/Node.js 实现一个函数，将JSON格式的API返回数据格式化为Markdown表格。要求包含中文注释和错误处理。";

  console.log(`📦 模型: deepseek-v4-flash`);
  console.log(`📝 需求: ${prompt}\n`);
  console.log("💻 生成的代码:\n");

  try {
    const response = await client.chat.completions.create({
      model: "deepseek-v4-flash",
      messages: [
        {
          role: "system",
          content: "你是一位资深 JavaScript 开发工程师，代码风格清晰、注释详尽（中文注释）。",
        },
        { role: "user", content: prompt },
      ],
      temperature: 0.3,
      max_tokens: 2048,
    });

    const code = response.choices[0].message.content;
    console.log(code);
    console.log("-".repeat(55));
    console.log(formatUsage(response.usage));
    console.log("💡 以上代码由 DeepSeek V4 闪龙 通过闪码付聚合API 生成");
  } catch (error) {
    console.error("❌ 代码生成失败:", error.message);
  }
}

// ============================================================
// 主函数
// ============================================================
async function main() {
  console.log("🌟 闪码付聚合API Node.js 调用示例");
  console.log(`🌐 平台: https://api.smfclaw.cn`);
  console.log(`🔗 Base URL: ${BASE_URL}`);
  console.log(`📦 默认模型: ${MODEL}`);
  console.log();

  // 检查 API Key
  if (API_KEY === "your-api-key-here") {
    console.warn("⚠️  请先设置 SMFCLAW_API_KEY 环境变量:");
    console.warn("    export SMFCLAW_API_KEY=\"your-api-key\"\n");
  }

  // 运行所有示例
  try {
    await singleTurnChat("请用一句话介绍闪码付聚合API的核心优势。");
    console.log();
    await streamingChat("请用100字介绍闪码付聚合API的DeepSeek V4闪龙模型的特点和价格。");
    console.log();
    await multiModelComparison();
    console.log();
    await deepseekCodeGeneration();
  } catch (error) {
    console.error("示例运行异常:", error.message);
  }

  console.log("\n" + "=".repeat(55));
  console.log("🎉 所有 Node.js 示例运行完毕！");
  console.log("💡 了解更多: https://api.smfclaw.cn");
  console.log("💡 闪码付聚合API — 国内直连，多模型聚合，一行代码调用顶尖AI");
}

// 运行
main().catch(console.error);
