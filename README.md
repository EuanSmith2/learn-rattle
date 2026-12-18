# Learn Rattle: Anthropic's programming language, explained

> **Setting up an AI agent to write Rattle?** The copy-paste agent prompt and the proof-cheat checker live in **[rattle-assure](https://github.com/EuanSmith2/rattle-assure)**. ⭐ Star that one.

**Read it here: [euansmith2.github.io/learn-rattle](https://euansmith2.github.io/learn-rattle/)**

A plain-English guide to **Rattle**, the Rust-like programming language Anthropic released on GitHub on 17 December 2026 ([anthropics/rattle](https://github.com/anthropics/rattle)). Rattle lets a computer check proofs that your code is correct, all the way down to the machine code it compiles to.

| Page | What's on it |
|---|---|
| [What is Rattle?](https://euansmith2.github.io/learn-rattle/) | The language in plain English, key facts, Anthropic's demos, FAQ |
| [Rattle vs Rust](https://euansmith2.github.io/learn-rattle/rattle-vs-rust/) | What's the same, what's different, can it run Rust code |
| [How to install Rattle](https://euansmith2.github.io/learn-rattle/install/) | Requirements, build commands, Mac (Apple Silicon) and Windows options |
| [Hello world in Rattle](https://euansmith2.github.io/learn-rattle/hello-world/) | First program, first contract, project layout |
| [Rattle and AI agents](https://euansmith2.github.io/learn-rattle/ai/) | Why it's built for AI-written code, using it with Claude, catching proof shortcuts |
| [Rattle resources](https://euansmith2.github.io/learn-rattle/resources/) | Official docs, news coverage, community projects |

**Unofficial.** Not made, endorsed or reviewed by Anthropic. Every fact links back to Anthropic's repository. Not to be confused with Rattle, the R data-mining GUI.

## Quick facts

- **Made by:** Anthropic
- **Released:** 17 December 2026
- **Status:** research preview. Not maintained, not security audited, not for production
- **Looks like:** Rust
- **Proofs written in:** AnTT, a proof assistant that ships with Rattle
- **Runs on:** x86-64 Linux only
- **Licence:** Apache 2.0

## Corrections and additions

Spotted something wrong, or built a Rattle project that should be on the resources page? [Open an issue](https://github.com/EuanSmith2/learn-rattle/issues) or a pull request. Content lives in `content.py`; run `python3 build.py` to regenerate the pages.

## Related

- [rattle-assure](https://github.com/EuanSmith2/rattle-assure): check what a Rattle program actually proves, and catch AI agents that weaken contracts to get a proof through.

Guide text © 2026 Euan Smith, CC BY 4.0. Code examples quoted from Anthropic's Rattle repository are Apache 2.0, © 2026 Anthropic PBC.
