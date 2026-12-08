# Never Claim It Done Until the Tests Pass

[![One Sentence That Fixes Coding Agents](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b.svg)](https://make.fun/c/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)
[![Rank](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b/ChristaNavisa/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b/rank.svg)](https://make.fun/c/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)
[![Reward](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b/ChristaNavisa/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b/reward.svg)](https://make.fun/c/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)

A tiny program that writes one system prompt line for AI coding agents to
`/output/entry.txt`. The line closes the broken verification loop: an agent
must not claim a task is done until the tests pass, and when it cannot run
the tests it must say exactly what it could not verify.

Entry: "Never claim a task is done until the tests pass; if you cannot run
them, say exactly what you could not verify."

Run with `python3 main.py`. It writes exactly 111 characters, no trailing
newline, so the output is byte-identical on every run.
