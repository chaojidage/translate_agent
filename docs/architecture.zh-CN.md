# 架构说明

GitHub 的 Markdown 原生支持 Mermaid，所以这份文档改成“图 + 少量文字”的形式，方便直接在仓库里阅读。

## 系统总览

```mermaid
flowchart LR
    User[用户命令行输入] --> CLI[subtitle_agent.cli]
    CLI --> Config[subtitle_agent.config]
    CLI --> Pipeline[subtitle_agent.pipeline]
    Pipeline --> Hash[源文件哈希与作业路径]
    CLI --> Transcription[subtitle_agent.transcription]
    Transcription --> Segments[带时间戳的分段]
    CLI --> Provider[翻译 Provider]
    Provider --> Translated[翻译后的分段]
    CLI --> Subtitles[subtitle_agent.subtitles]
    Segments --> Subtitles
    Translated --> Subtitles
    Subtitles --> SRT[双语 SRT]
    Pipeline --> Manifest[manifest.json]
    CLI --> Samples[抽样结果]
```

这个仓库本质上是一个以 CLI 为入口的字幕流水线。CLI 负责把配置、作业构建、转录、翻译、字幕渲染和最终结果串起来。

## 运行流程

```mermaid
sequenceDiagram
    participant U as 用户
    participant C as CLI
    participant P as Pipeline
    participant T as 转录模块
    participant R as 翻译 Provider
    participant S as 字幕渲染器

    U->>C: 用 --input <video> 执行命令
    C->>P: build_job(source_path, output_root)
    P-->>C: 返回作业元数据和输出路径
    C->>P: should_skip_job(job)
    alt manifest 与源文件哈希匹配
        P-->>C: 可以跳过
        C-->>U: 返回 skipped 结果
    else 尚未处理
        C->>T: transcribe_video(source_path)
        T-->>C: language + segments
        C->>R: translate(segments)
        R-->>C: 按 segment index 返回译文
        C->>S: render_srt(cues)
        S-->>C: .srt 文本
        C->>P: write_manifest(job, language, cue_count)
        C-->>U: 返回 completed 结果和抽样字幕
    end
```

## 模块边界

### `subtitle_agent.cli`

负责流程编排和用户可见输出。它应该尽量保持轻量，只做参数解析、阶段调用和结构化结果返回。

### `subtitle_agent.config`

负责从环境变量和 CLI 覆盖项里读取公开版配置。原来机器绑定的本地路径，就是在这里被替换掉的。

### `subtitle_agent.pipeline`

负责定义作业身份：

- 源文件哈希
- 输出目录
- 字幕目标路径
- manifest 路径
- skip 逻辑

这部分其实就是可重复执行能力的 harness 边界。

### `subtitle_agent.transcription`

封装 `faster-whisper`，把模型输出转换成内部统一使用的 `Segment` 对象，并保证索引和时间戳稳定。

### `subtitle_agent.translation`

负责三件事：

- 分段分批
- 翻译 provider 抽象
- 默认的 OpenAI-compatible provider

这里是未来扩展其他翻译后端时最主要的接口位置。

### `subtitle_agent.subtitles`

负责把原文和译文拼装成双语 SRT，并提供少量抽样辅助函数，方便结果检查。

## 产物关系

```mermaid
flowchart TD
    Video[输入视频]
    Original[segments.original.json]
    Translated[segments.translated.json]
    Subtitle[video.bilingual.srt]
    Manifest[manifest.json]

    Video --> Original
    Original --> Translated
    Original --> Subtitle
    Translated --> Subtitle
    Video --> Manifest
    Subtitle --> Manifest
```

这些中间和最终产物不是“顺手留下来的文件”，而是设计的一部分。它们让重跑更便宜，也让排查问题更直接。

## 为什么这样设计

- CLI 入口简单，易于安装和说明
- 基于 manifest 的流水线更容易做到幂等重跑
- 翻译阶段通过 provider 边界隔离外部依赖
- 中间产物让失败更容易定位
- 仓库可以保持纯源码，同时本地运行仍然有完整输出
