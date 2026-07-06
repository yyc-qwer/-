# 微信AI伴侣

一个接入微信、支持文字聊天与实时语音通话的AI伴侣系统。

## 项目简介

本项目基于 KouriChat 微信机器人框架，结合大语言模型（DeepSeek / 通义千问），实现：
- 微信自动回复，具备个性化AI人格
- 网页端实时语音通话（ASR → LLM → TTS）
- 对话记忆系统，越聊越懂你

## 项目结构

```
ai-companion-wechat/
├── config/              # 配置文件
│   └── settings.py      # API Key、人格设定等
├── docs/                # 项目文档
│   ├── 开发计划.md
│   └── 分工说明.md
├── src/                 # 源代码
│   └── main.py          # 主入口
├── .gitignore           # Git忽略规则
├── requirements.txt     # Python依赖
└── README.md            # 本文件
```

## 快速开始

### 1. 安装依赖

```bash
pip install -r requirements.txt
```

### 2. 配置API Key

打开 `config/settings.py`，填入你的 API Key：
- 大模型 API Key（DeepSeek / 通义千问）
- 语音识别 API Key（科大讯飞）

### 3. 运行

```bash
python src/main.py
```

## 技术栈

| 组件 | 选择 |
|------|------|
| 大语言模型 | DeepSeek V3 / 通义千问 |
| 微信接入 | KouriChat |
| 语音识别 | 科大讯飞实时ASR |
| 语音合成 | Edge TTS（免费） |
| 后端框架 | FastAPI |
| 通信方式 | WebSocket |

## 开发团队

6人实训小组 —— 详见 `docs/分工说明.md`
