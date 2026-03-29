# 架构说明

## 总览

`subtitle_agent` 是一个以流水线为核心的小型项目。CLI 接收视频路径后，会基于源文件生成作业标识，完成语音转录、分段翻译、双语 SRT 渲染，并写出最终产物。

## 模块划分

- `subtitle_agent.cli`
  负责串起整条流程，并写出最终结果。
- `subtitle_agent.pipeline`
  负责作业元数据、输出路径、源文件哈希、manifest 写入和 skip 逻辑。
- `subtitle_agent.transcription`
  封装 `faster-whisper`，把原始结果转换成内部使用的 `Segment` 对象。
- `subtitle_agent.translation`
  负责分批、provider 构建，以及默认的 OpenAI-compatible 翻译实现。
- `subtitle_agent.subtitles`
  负责把双语字幕条目格式化为 `.srt` 文本，并提供轻量抽样能力。
- `subtitle_agent.config`
  从环境变量和 CLI 参数中读取对外可公开的运行配置。

## 数据流

1. CLI 解析输入视频路径和运行配置。
2. Pipeline 对源文件计算哈希，并生成输出位置。
3. 如果 manifest 与字幕文件都已存在且哈希匹配，则直接跳过。
4. 转录阶段输出带时间戳的原文分段。
5. 翻译 provider 对分段分批并完成翻译。
6. 字幕渲染器输出双语 `.srt` 文件。
7. Manifest 记录源文件哈希、输出路径、语言和字幕条目数量。

## 扩展点

最重要的扩展点是翻译 provider 边界。当前仓库内置的是 OpenAI-compatible provider，这样既能保持实现简单，也为未来接入其他后端留下清晰接口。

## 开源边界

仓库故意不保存原始视频和生成产物。这样做可以减小源码体积，避免公开大文件或版权敏感文件，也能让仓库边界更清晰。
