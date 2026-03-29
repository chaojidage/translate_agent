# Spec Process

GitHub supports Mermaid diagrams in Markdown, so this document shows the spec workflow visually before explaining why it matters.

## Flow

```mermaid
flowchart LR
    Idea[Idea or Release Goal] --> Boundary[Define Public Boundary]
    Boundary --> Spec[Write Design Spec]
    Spec --> Plan[Write Implementation Plan]
    Plan --> TDD[Test-First Changes]
    TDD --> Verify[Verify Tests and Packaging]
    Verify --> Publish[Publish to GitHub]
```

## Why It Exists

This project was not treated as "just a script." Even for a small automation tool, the release process benefits from a lightweight design step before editing code.

## What Each Step Does

### Idea or Release Goal

Start by naming the real goal. In this case, the goal was not only "make subtitles," but "turn a personal tool into a public repository that other people can run."

### Define Public Boundary

Decide what belongs in the repository and what must stay outside it:

- source code
- tests
- docs
- packaging metadata
- no raw media
- no generated outputs

This step is what prevents accidental publication of the wrong files.

### Write Design Spec

The design spec captures the intended shape of the release:

- source-only repository boundary
- media relocation strategy
- MIT licensing
- direct-run requirement
- bilingual documentation
- pluggable translation backend
- harness philosophy

### Write Implementation Plan

The plan turns design into execution order. It defines which files to touch, what to migrate, what to verify, and how to prepare the first public commit.

### Test-First Changes

Behavior changes should be covered with tests first. In this project that included configuration loading, translation-provider boundaries, and CLI argument behavior.

### Verify Tests and Packaging

Before publishing, the repository should prove a few things:

- tests pass
- `pip install -e .` works
- CLI help is readable
- repository contents match the public boundary

### Publish to GitHub

Only after the repository boundary and verification steps are stable should the first public push happen.

## Why This Matters

The spec process prevents accidental open-sourcing of the wrong files, helps stabilize public interfaces, and turns a personal workspace into a project others can actually understand and run.
