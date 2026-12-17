# LFLong2 — Long-Term AI-Assisted Development History

## 1. Background

LFLong2 is an independent developer working on MetaTrader 5 automated
trading systems using MQL5. The development effort began with
AI-assisted programming and evolved into a long-term personal R&D
process involving strategy research, software implementation,
debugging, version iteration, and backtesting. The developer defines
the trading methodology and system requirements; AI tools assist with
implementation, technical problem-solving, code review, and workflow.

## 2. Evolution of AI-Assisted Development

The journey began with ChatGPT, with concrete MQL5 compile/debug
records from February 2025. Tools used since, at different stages:
ChatGPT, Doubao, Grok, Google Gemini, DeepSeek, an MT5-platform AI
(identity to be verified), Claude beginning with version 4.5, and
Muse. This is one trading system and one EA main line carried from
tool to tool through daily revision, debugging and backtesting, not
independent demo projects by each tool. Exact start dates per tool
remain to be verified from records.

## 3. Long-Term Engineering Work

Research and implementation areas include MACD peak/trough structure
and divergence, OsMA momentum contraction and expansion,
multi-timeframe trend confirmation and execution, candlestick
structure, automated entry/position/exit logic, risk management, and
backtesting with per-deal evidence. The methodology originates from
the developer's own research and trading experience.

## 4. Practical Limitations Encountered in AI Coding

Challenges include loss of context across very long source files,
incomplete module modifications, syntax/API errors, unintended changes
to existing logic, consistency across versions, and the gap between
understanding a strategy concept and implementing it faithfully.
Generating code sections is not equivalent to maintaining a complete,
reliable software system. Hence the workflow: fixed rule baseline,
modular implementation, compile checks, segmented backtests, per-deal
evidence, regression checks.

## 5. Relationship to the Public Repository

`lflong2/ssfk227` originated from practical MT5 backtesting needs: a
Python tool extracting and analyzing strategy-tester logs into
structured performance statistics. It is part of a broader private
development workflow. EA source code, proprietary rules, strategy
research and internal testing materials remain private.

## 6. Current Development Scale

Developer-reported, verified on the development machine 2026-12-17:
259 MQL5 source files (approx. 7.7 MB, largest single EA approx.
341 KB, several thousand lines each); 54 source files retained in the
private GitHub EA archive. The main EA line went through versions
1.03 to 1.89 and beyond, with thousands of revisions.

## 7. Why Advanced Coding Tools Matter

The challenge is maintaining a large, evolving system while preserving
the original trading logic: long-context understanding, multi-file
analysis, consistent module changes, independent review, structured
testing and regression verification, and long-term continuity.

## 8. Developer Statement

This is sustained independent work combining personal trading
research, MQL5 development, AI-assisted engineering, and repeated
backtesting. AI tools are collaborators in implementation; the
methodology, requirements, decisions and verification remain with the
developer.
