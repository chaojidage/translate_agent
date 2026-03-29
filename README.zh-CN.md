# Subtitle Agent

[English](./README.md) | [Chinese / 简体中文](./README.zh-CN.md)

[![CI](https://github.com/chaojidage/translate_agent/actions/workflows/ci.yml/badge.svg)](https://github.com/chaojidage/translate_agent/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](./LICENSE)
![Python](https://img.shields.io/badge/Python-3.11%2B-blue)

通过本地转录和可插拔翻译后端，从本地视频生成双语字幕文件。

## 项目作用

- 将本地视频转录成带时间戳的原文分段
- 通过 OpenAI-compatible 翻译后端把分段翻译成简体中文
- 输出双语 `.srt` 字幕文件
- 保存 manifest 和中间 JSON，方便重复执行与排查问题

## 环境要求

- Python 3.11 及以上
- 系统环境中可直接调用 `ffmpeg`
- 一个 OpenAI-compatible 翻译接口的 API Key

## 安装

```powershell
python -m pip install -e .
```

## 配置

可以参考 `.env.example`，或者直接设置环境变量：

```powershell
$env:SUBTITLE_AGENT_TRANSLATION_PROVIDER="openai-compatible"
$env:SUBTITLE_AGENT_TRANSLATION_BASE_URL="https://api.deepseek.com"
$env:SUBTITLE_AGENT_TRANSLATION_API_KEY="your_api_key_here"
$env:SUBTITLE_AGENT_TRANSLATION_MODEL="deepseek-chat"
```

## 运行

```powershell
python -m subtitle_agent.cli --input D:\path\to\video.mp4
```

默认输出目录为 `output/<视频文件名>/`，其中会生成：

- `<视频文件名>.bilingual.srt`
- `manifest.json`
- `segments.original.json`
- `segments.translated.json`

## 仓库边界

这个仓库只保存源码、测试和文档，不保存原始视频和生成产物。在当前工作机上，这些媒体已被迁移到 `D:\workspace\translate-media`。

## 文档

- [English README](./README.md)
- [架构说明](./docs/architecture.zh-CN.md)
- [Architecture (EN)](./docs/architecture.en.md)
- [Spec 过程](./docs/spec-process.zh-CN.md)
- [Spec Process (EN)](./docs/spec-process.en.md)
- [Harness 思想](./docs/harness-thinking.zh-CN.md)
- [Harness Thinking (EN)](./docs/harness-thinking.en.md)
