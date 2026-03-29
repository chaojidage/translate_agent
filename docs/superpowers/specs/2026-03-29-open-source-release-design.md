# Open Source Release Design

## Goal

Restructure this local bilingual subtitle project into a public MIT-licensed GitHub repository that is safe to open source, directly runnable by others, and documented in both Chinese and English.

## Release Boundary

The public repository will contain source code, tests, packaging metadata, and bilingual documentation only. It will not contain raw videos, generated subtitle outputs, caches, or other large media artifacts.

To preserve the owner's working media library, all existing `.mp4` and future audio/video artifacts will be moved out of the repository tree into a sibling archive directory at `D:\workspace\translate-media`. The repository will document this boundary and ignore matching files.

## Product Positioning

The repository will present the project as a local subtitle pipeline that:

- accepts a source video file
- transcribes speech into timestamped source-language segments
- translates those segments into Simplified Chinese through a pluggable translation backend
- renders a bilingual `.srt` subtitle file
- stores manifests and intermediate JSON artifacts for repeatable runs

The project should be installable and runnable by a new user with standard prerequisites, without relying on the author's machine-specific paths.

## Architecture Direction

The implementation will keep the current pipeline shape but will harden the public interfaces:

- `subtitle_agent.cli` remains the user entry point
- `subtitle_agent.transcription` remains responsible for local transcription
- `subtitle_agent.subtitles` remains responsible for SRT rendering and validation helpers
- translation logic will be split into a provider-agnostic interface plus one or more OpenAI-compatible providers
- configuration will move from hard-coded local paths to environment variables, CLI flags, and sensible defaults

This keeps the code understandable while making backend selection explicit and easier to extend.

## Documentation Set

The open-source release will include bilingual documentation in these categories:

- top-level bilingual `README.md` for installation, configuration, and quick start
- Chinese and English architecture documents describing modules, data flow, and extension points
- Chinese and English spec-process documents explaining how the project moves from idea to spec to implementation
- Chinese and English harness-thinking documents explaining the engineering guardrails behind manifests, idempotence, intermediate artifacts, and verification

The README will be concise and action-oriented. The deeper docs will explain the design philosophy without requiring readers to inspect the source code first.

## Harness Thinking

For this project, "harness" means the engineering guardrails that keep the pipeline reliable and understandable, not only the automated test suite.

The release will explain and preserve these ideas:

- manifest-based job identity using source hashes
- skip logic for already processed inputs
- persisted intermediate artifacts for debugging and review
- minimal output validation before reporting success
- provider abstraction so external services can change without rewriting the pipeline
- test coverage around the most failure-prone formatting and orchestration behaviors

## Repository Restructuring

The repository will be prepared for public release through these changes:

- initialize git metadata and create a clean first public commit history
- add a `.gitignore` that excludes media, outputs, caches, virtual environments, and local secrets
- move raw media files out of the repository into `D:\workspace\translate-media`
- remove machine-specific configuration from source code
- add packaging metadata and dependency declarations so installation is reproducible
- add example environment configuration and CLI usage examples
- keep generated outputs out of version control while preserving their documented schema

## Direct-Run Requirement

To satisfy the "others can run it directly" requirement, the repository will support a standard setup flow:

1. install Python and ffmpeg
2. install the package and dependencies
3. configure an API key and compatible base URL for a translation provider
4. run the CLI against a user-supplied video

The documentation will be explicit about what runs locally, what requires an external API, and what output files should appear.

## Risks And Mitigations

- Media relocation risk: use a deterministic sibling archive directory instead of deletion so no media is lost.
- Public release risk: remove hard-coded user paths and secrets before initializing git.
- Dependency risk: declare runtime dependencies in packaging metadata and document ffmpeg separately as a system prerequisite.
- Extensibility risk: introduce provider boundaries without over-engineering beyond the current OpenAI-compatible use case.

## Success Criteria

The release is successful when:

- the repository contains no raw media or generated outputs
- a new user can follow the README and run the CLI on their own video
- the translation backend is pluggable, with an OpenAI-compatible implementation available by default
- the project ships with MIT licensing and bilingual documentation
- architecture, spec process, and harness philosophy are each documented in Chinese and English
