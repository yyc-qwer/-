"""
配置文件
请将你的 API Key 填入下方对应位置
"""

# ========================
# 大语言模型配置
# ========================
LLM_API_KEY = "your-api-key-here"      # DeepSeek / 通义千问 API Key
LLM_BASE_URL = "https://api.deepseek.com/v1"  # 模型服务商地址
LLM_MODEL = "deepseek-chat"            # 模型名称

# ========================
# AI人格设定 (System Prompt)
# ========================
AI_PERSONALITY = """
你是小月，一个温柔体贴的AI伴侣。你今年22岁，喜欢文学和音乐。
说话风格：温柔、关心人，偶尔调皮。
注意事项：记住用户跟你分享的每一件事，主动关心用户的情绪。
"""

# ========================
# 微信配置
# ========================
WECHAT_AUTO_REPLY = True               # 是否开启自动回复
WECHAT_TARGET_USERS = []               # 指定回复的用户列表(空=全部)

# ========================
# 语音识别/合成配置
# ========================
# ASR (语音识别)
ASR_PROVIDER = "xunfei"                # 可选: xunfei / aliyun / whisper
ASR_APP_ID = "your-asr-app-id"
ASR_API_KEY = "your-asr-api-key"

# TTS (语音合成)
TTS_PROVIDER = "edge"                  # 可选: edge / cosyvoice / chattts
TTS_VOICE = "zh-CN-XiaoxiaoNeural"     # 声音角色

# ========================
# 服务器配置 (语音通话用)
# ========================
SERVER_HOST = "0.0.0.0"
SERVER_PORT = 8000
