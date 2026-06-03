#!/usr/bin/env bash
# ============================================================
# 闪码付聚合API (api.smfclaw.cn) curl 命令行调用示例
# ============================================================
# 本脚本提供完整的 curl 命令行调用示例，适合：
#   - 快速测试 API 连通性
#   - Shell 脚本集成
#   - 无需安装任何 SDK 的环境
#
# 使用方法:
#   1. 设置 API Key:  export SMFCLAW_API_KEY="your-key"
#   2. 运行脚本:      bash examples.sh
#   3. 运行单个示例:   bash examples.sh chat
#                     bash examples.sh stream
#                     bash examples.sh list-models
#                     bash examples.sh image
#
# 官网: https://api.smfclaw.cn
# ============================================================

set -e

# ---------- 配置 ----------
API_KEY="${SMFCLAW_API_KEY:-your-api-key-here}"
BASE_URL="${SMFCLAW_BASE_URL:-https://api.smfclaw.cn/v1}"

# 颜色输出
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
CYAN='\033[0;36m'
NC='\033[0m' # No Color

print_header() {
    echo ""
    echo -e "${CYAN}============================================================${NC}"
    echo -e "${CYAN}$1${NC}"
    echo -e "${CYAN}============================================================${NC}"
}

print_success() {
    echo -e "${GREEN}✅ $1${NC}"
}

print_error() {
    echo -e "${RED}❌ $1${NC}"
}

print_info() {
    echo -e "${BLUE}💡 $1${NC}"
}

# ============================================================
# 示例0: 列出可用模型
# ============================================================
example_list_models() {
    print_header "示例0: 列出闪码付聚合API支持的模型"

    print_info "查询闪码付聚合API支持的所有模型列表"

    curl -s "${BASE_URL}/models" \
        -H "Authorization: Bearer ${API_KEY}" \
        | python3 -m json.tool 2>/dev/null || \
    curl -s "${BASE_URL}/models" \
        -H "Authorization: Bearer ${API_KEY}"

    print_success "模型列表获取完成"
}

# ============================================================
# 示例1: 基础对话 - DeepSeek V4 闪龙
# ============================================================
example_chat() {
    print_header "示例1: 基础对话 - DeepSeek V4 闪龙 Flash (闪码付聚合API)"

    local prompt="${1:-请用一句话介绍闪码付聚合API的核心优势。}"

    print_info "模型: deepseek-v4-flash"
    print_info "价格: 约 ¥20/亿tokens"
    print_info "提示词: ${prompt}"
    echo ""

    curl -s "${BASE_URL}/chat/completions" \
        -H "Content-Type: application/json" \
        -H "Authorization: Bearer ${API_KEY}" \
        -d "{
            \"model\": \"deepseek-v4-flash\",
            \"messages\": [
                {\"role\": \"system\", \"content\": \"你是闪码付聚合API的智能助手，回答简洁专业。\"},
                {\"role\": \"user\", \"content\": \"${prompt}\"}
            ],
            \"temperature\": 0.7,
            \"max_tokens\": 512
        }" | python3 -m json.tool 2>/dev/null || cat

    print_success "DeepSeek V4 闪龙对话完成"
}

# ============================================================
# 示例2: GPT-5.5 对话
# ============================================================
example_gpt55() {
    print_header "示例2: GPT-5.5 对话 (闪码付聚合API)"

    local prompt="${1:-请分析人工智能对未来教育的影响，列出3个关键变革。}"

    print_info "模型: gpt-5.5"
    print_info "提示词: ${prompt}"
    echo ""

    curl -s "${BASE_URL}/chat/completions" \
        -H "Content-Type: application/json" \
        -H "Authorization: Bearer ${API_KEY}" \
        -d "{
            \"model\": \"gpt-5.5\",
            \"messages\": [
                {\"role\": \"system\", \"content\": \"你是一位教育科技专家。\"},
                {\"role\": \"user\", \"content\": \"${prompt}\"}
            ],
            \"temperature\": 0.8,
            \"max_tokens\": 1024
        }" | python3 -m json.tool 2>/dev/null || cat

    print_success "GPT-5.5 对话完成"
}

# ============================================================
# 示例3: Claude Opus 4 对话
# ============================================================
example_claude() {
    print_header "示例3: Claude Opus 4 对话 (闪码付聚合API)"

    local prompt="${1:-请用英文写一篇200字的短文，主题是The Future of API Aggregation。}"

    print_info "模型: claude-opus-4"
    print_info "Claude Opus 4 擅长长文本分析和创意写作"
    print_info "提示词: ${prompt}"
    echo ""

    curl -s "${BASE_URL}/chat/completions" \
        -H "Content-Type: application/json" \
        -H "Authorization: Bearer ${API_KEY}" \
        -d "{
            \"model\": \"claude-opus-4\",
            \"messages\": [
                {\"role\": \"user\", \"content\": \"${prompt}\"}
            ],
            \"temperature\": 0.9,
            \"max_tokens\": 1024
        }" | python3 -m json.tool 2>/dev/null || cat

    print_success "Claude Opus 4 对话完成"
}

# ============================================================
# 示例4: 流式输出
# ============================================================
example_stream() {
    print_header "示例4: 流式输出 (闪码付聚合API Streaming)"

    local prompt="${1:-请用50字介绍闪码付聚合API。}"

    print_info "模型: deepseek-v4-flash"
    print_info "模式: 流式输出 (stream=true)"
    print_info "流式输出适合聊天机器人等需要实时反馈的场景"
    print_info "提示词: ${prompt}"
    echo ""
    echo -e "${YELLOW}--- 流式响应开始 ---${NC}"
    echo ""

    curl -s -N "${BASE_URL}/chat/completions" \
        -H "Content-Type: application/json" \
        -H "Authorization: Bearer ${API_KEY}" \
        -d "{
            \"model\": \"deepseek-v4-flash\",
            \"messages\": [
                {\"role\": \"user\", \"content\": \"${prompt}\"}
            ],
            \"temperature\": 0.7,
            \"max_tokens\": 512,
            \"stream\": true
        }"

    echo ""
    echo -e "${YELLOW}--- 流式响应结束 ---${NC}"
    print_success "流式输出完成"
}

# ============================================================
# 示例5: 多轮对话
# ============================================================
example_multi_turn() {
    print_header "示例5: 多轮对话 (闪码付聚合API)"

    print_info "模型: deepseek-v4-flash"
    print_info "演示保持上下文的多轮对话"
    echo ""

    # 第一轮
    print_info "[第1轮] 用户: 你好，我想了解一下闪码付聚合API的DeepSeek V4闪龙模型"
    echo ""
    ROUND1=$(curl -s "${BASE_URL}/chat/completions" \
        -H "Content-Type: application/json" \
        -H "Authorization: Bearer ${API_KEY}" \
        -d "{
            \"model\": \"deepseek-v4-flash\",
            \"messages\": [
                {\"role\": \"user\", \"content\": \"你好，我想了解一下闪码付聚合API的DeepSeek V4闪龙模型\"}
            ],
            \"temperature\": 0.7,
            \"max_tokens\": 256
        }")

    REPLY1=$(echo "$ROUND1" | python3 -c "import sys,json; d=json.load(sys.stdin); print(d['choices'][0]['message']['content'])" 2>/dev/null || echo "$ROUND1")
    echo -e "${GREEN}助手: ${REPLY1}${NC}"
    echo ""

    # 第二轮（引用上文的"闪龙"来测试上下文）
    print_info "[第2轮] 用户: 那它的价格是多少？"
    echo ""
    ROUND2=$(curl -s "${BASE_URL}/chat/completions" \
        -H "Content-Type: application/json" \
        -H "Authorization: Bearer ${API_KEY}" \
        -d "{
            \"model\": \"deepseek-v4-flash\",
            \"messages\": [
                {\"role\": \"user\", \"content\": \"你好，我想了解一下闪码付聚合API的DeepSeek V4闪龙模型\"},
                {\"role\": \"assistant\", \"content\": $(echo "$REPLY1" | python3 -c "import sys,json; print(json.dumps(sys.stdin.read()))" 2>/dev/null || echo "\"$REPLY1\"")},
                {\"role\": \"user\", \"content\": \"那它的价格是多少？\"}
            ],
            \"temperature\": 0.7,
            \"max_tokens\": 256
        }")

    REPLY2=$(echo "$ROUND2" | python3 -c "import sys,json; d=json.load(sys.stdin); print(d['choices'][0]['message']['content'])" 2>/dev/null || echo "$ROUND2")
    echo -e "${GREEN}助手: ${REPLY2}${NC}"

    print_success "多轮对话完成"
    print_info "注意观察第二轮的回复是否关联了第一轮提到的'闪龙'模型"
}

# ============================================================
# 示例6: 图片生成
# ============================================================
example_image() {
    print_header "示例6: GPT-Image-2 图片生成 (闪码付聚合API)"

    local prompt="${1:-一只可爱的橙色猫咪坐在窗台上看日落，窗外是城市天际线，温暖柔和的光线，数字艺术风格}"

    print_info "模型: gpt-image-2"
    print_info "提示词: ${prompt}"
    echo ""

    curl -s "${BASE_URL}/images/generations" \
        -H "Content-Type: application/json" \
        -H "Authorization: Bearer ${API_KEY}" \
        -d "{
            \"model\": \"gpt-image-2\",
            \"prompt\": \"${prompt}\",
            \"n\": 1,
            \"size\": \"1024x1024\",
            \"quality\": \"standard\"
        }" | python3 -m json.tool 2>/dev/null || cat

    print_success "图片生成请求完成"
    print_info "如果返回了URL，可以直接在浏览器中打开查看生成的图片"
}

# ============================================================
# 示例7: 健康检查
# ============================================================
example_health() {
    print_header "示例7: API 健康检查"

    print_info "检查闪码付聚合API服务状态..."
    echo ""

    HTTP_CODE=$(curl -s -o /dev/null -w "%{http_code}" "${BASE_URL}/models" \
        -H "Authorization: Bearer ${API_KEY}")

    if [ "$HTTP_CODE" = "200" ]; then
        print_success "闪码付聚合API 服务正常 (HTTP ${HTTP_CODE})"
        print_info "可以正常调用所有模型"
    else
        print_error "API 返回状态码: ${HTTP_CODE}"
        print_info "请检查 API Key 和网络连接"
        print_info "官网: https://api.smfclaw.cn"
    fi
}

# ============================================================
# 主入口
# ============================================================
main() {
    echo -e "${CYAN}"
    echo "╔══════════════════════════════════════════════════════════╗"
    echo "║       闪码付聚合API curl 命令行调用示例集                ║"
    echo "║       官网: https://api.smfclaw.cn                       ║"
    echo "║       Base URL: ${BASE_URL}          ║"
    echo "╚══════════════════════════════════════════════════════════╝"
    echo -e "${NC}"

    # 检查 API Key
    if [ "$API_KEY" = "your-api-key-here" ]; then
        echo -e "${YELLOW}⚠️  请先设置 SMFCLAW_API_KEY 环境变量${NC}"
        echo "   export SMFCLAW_API_KEY=\"your-api-key\""
        echo ""
    fi

    local example="${1:-all}"

    case "$example" in
        list-models)
            example_list_models
            ;;
        chat)
            example_chat "${2:-}"
            ;;
        gpt)
            example_gpt55 "${2:-}"
            ;;
        claude)
            example_claude "${2:-}"
            ;;
        stream)
            example_stream "${2:-}"
            ;;
        multi)
            example_multi_turn
            ;;
        image)
            example_image "${2:-}"
            ;;
        health)
            example_health
            ;;
        all|*)
            example_health
            echo ""
            example_list_models
            echo ""
            example_chat
            echo ""
            example_gpt55
            echo ""
            example_claude
            echo ""
            example_stream
            echo ""
            example_multi_turn
            echo ""
            example_image

            print_header "🎉 所有示例运行完毕！"
            print_info "了解更多: https://api.smfclaw.cn"
            print_info "闪码付聚合API — 国内直连，多模型聚合，一行代码调用顶尖AI"
            ;;
    esac
}

# 运行主函数
main "$@"
