# Spec Process

## Why It Exists

This project was not treated as "just a script." Even for a small automation tool, the release process benefits from a lightweight design step before editing code.

## Flow

1. Clarify the release goal and public boundary.
2. Decide what belongs in the repository and what must stay outside it.
3. Write a design spec that captures architecture, documentation scope, and release constraints.
4. Convert that spec into an implementation plan with explicit tasks.
5. Execute code changes with tests first where behavior changes.
6. Verify the public tree, packaging, and test suite before publishing.

## What The Spec Captured

- Source-only repository boundary
- Media relocation strategy
- MIT licensing
- Direct-run requirement for new users
- Bilingual documentation scope
- Pluggable translation backend direction
- Harness philosophy for repeatable pipeline runs

## Why This Matters

The spec process prevents accidental open-sourcing of the wrong files, helps stabilize public interfaces, and turns a personal workspace into a project others can actually understand and run.
