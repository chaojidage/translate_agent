# Harness 思想

GitHub 的 Markdown 支持 Mermaid，所以这份文档用一张图先说明：这条流水线为什么能在重复运行和失败重试时保持可控。

## Harness 模型

```mermaid
flowchart TD
    Source[源视频] --> Hash[源文件哈希]
    Hash --> Skip{Manifest 是否匹配?}
    Skip -- 是 --> Reuse[跳过已有作业]
    Skip -- 否 --> Transcribe[执行转录]
    Transcribe --> Original[segments.original.json]
    Original --> Translate[翻译分段]
    Translate --> Translated[segments.translated.json]
    Translated --> Render[渲染双语 SRT]
    Render --> Subtitle[video.bilingual.srt]
    Subtitle --> Validate[格式与输出检查]
    Validate --> Manifest[manifest.json]
    Manifest --> NextRun[让下一次运行更安全]
```

## 定义

在这个项目里，`harness` 指的是围绕流水线建立的工程护栏，而不只是单元测试本身。目标是让重复执行、问题排查和结果确认都更可控。

## 核心思想

### 源文件身份

每个作业都和源文件哈希绑定。这样 skip 逻辑才有意义，也能避免误用过期产物。

### 可幂等重跑

如果 manifest 和最终字幕文件已经和当前源文件哈希一致，流水线就可以跳过，不必每次都重新计算。

### 中间产物可见

流水线会保存 `segments.original.json` 和 `segments.translated.json`。这样即使最终 SRT 有问题，也能快速定位是转录阶段还是翻译阶段出了偏差。

### 聚焦式校验

项目不会试图自动证明字幕“翻得好不好”，而是优先校验软件真正能稳定负责的部分：

- 顺序是否正确
- 内容是否非空
- 格式是否稳定
- 预期输出文件是否存在

### 外部依赖可替换

翻译阶段被抽象到 provider 边界之后，外部 API 的变化就不会直接把整条流水线绑死在某一种服务上。

## 为什么重要

如果没有 harness 思想，音视频流水线很容易退化成“偶尔能跑通一次”的脚本。加上这些护栏之后，它才更像一个可维护、可重复使用的工具。
