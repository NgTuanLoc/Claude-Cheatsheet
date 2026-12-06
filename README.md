# Claude Cheatsheet

Self-contained HTML cheat sheets. Each file is a single page with its own styles and scripts — open it directly in a browser, no build step.

| File | What it covers |
| --- | --- |
| [`dotnet-cheatsheet.html`](dotnet-cheatsheet.html) | Copy-paste C#, ASP.NET Core and data-access patterns for .NET 10 LTS / C# 14. It opens with `shop.cs`, a whole orders API in one annotated file, and has a task finder, interactive DI / configuration / middleware widgets and a step-through of one request on the thread pool. |
| [`sql-server-cheatsheet.html`](sql-server-cheatsheet.html) | Copy-paste T-SQL for SQL Server 2025 and Azure SQL — queries, joins, window functions, locking and isolation, indexing and tuning. It opens with `shop.sql`, a whole orders database in one annotated script, and has interactive widgets. |
| [`react-javascript-cheatsheet.html`](react-javascript-cheatsheet.html) | JavaScript, TypeScript and React patterns for React 19.3, TypeScript 7 and ES2026. It opens with `main.tsx`, a whole app in one annotated file, and has event-loop, re-render and effect widgets. |
| [`angular-cheatsheet.html`](angular-cheatsheet.html) | Signal-first, zoneless, OnPush patterns for Angular 22.3, TypeScript 6, RxJS 7 and NgRx 22. It opens with a whole shop app in one annotated listing, and has change-detection, injector, flattening-operator and template-translator widgets. |
| [`go-cheatsheet.html`](go-cheatsheet.html) | Everyday Go 1.27, from syntax to a production web service: values and pointers, structs, slices and maps, interfaces and generics (with 1.27 generic methods), errors, iterators, goroutines, channels and context, `net/http`, JSON (with `encoding/json/v2`), `slog` and `database/sql`, then testing, profiling, modules, tooling and shipping. It opens with a whole orders service in one annotated listing (`go.mod`, `main.go` and the commands you run). A diagram opens every section; step-throughs follow `defer`, an error travelling up, an iterator, one HTTP request and one query, and show `append` sharing and copying memory. |
| [`rust-cheatsheet.html`](rust-cheatsheet.html) | Everyday Rust 1.100 (edition 2024) for developers coming from C# or TypeScript: Cargo, ownership, borrowing and lifetimes (with a memory stepper and a decoder for the common compiler errors), structs, enums and pattern matching, `Option` and `Result`, traits and generics, collections, iterators and closures, errors with `thiserror` and `anyhow`, testing, threads and shared state, async Tokio, serde JSON, an axum web API, files and `clap`. It opens with a whole axum orders API in one annotated `main.rs`; step-throughs follow one iterator chain, one `.await` and one axum request, and every code sample was compile-checked. |
| [`docker-kubernetes-cheatsheet.html`](docker-kubernetes-cheatsheet.html) | Docker, Compose, kubectl and manifest patterns for shipping .NET 10 services to AKS on Kubernetes 1.37. It opens with the shop-api repo in one annotated listing (Dockerfile, Compose file, manifests and CI script), and has Docker-to-Kubernetes, rollout and resources widgets. |
| [`claude-code-cheatsheet.html`](claude-code-cheatsheet.html) | Everyday use of Claude Code 2.1, Anthropic's coding agent: prompting and plan mode, keeping long sessions sharp (context, rewind, sessions, models), setting up a repo (CLAUDE.md, permission modes and rules, settings), extending it with skills, subagents, hooks, MCP servers and plugins, and running it with `claude -p`, GitHub Actions and parallel worktrees. It opens with a repo's whole Claude Code setup in one annotated listing. A diagram opens every section, step-through diagrams follow one turn, one MCP call and one `@claude` run in CI, and there is a permission-rule tester and pickers for the command, the feature and the fix. |
| [`ai-engineer-cheatsheet.html`](ai-engineer-cheatsheet.html) | Everyday AI engineering in Python with the Claude API (`anthropic` 2.17, API version 2026-10-21): tokens and cost, choosing a model, the Messages API, streaming, structured output, images and PDFs, retries, prompting and context engineering, embeddings, chunking, pgvector, RAG with citations and reranking, tool use, agent patterns, MCP, memory and agent SDKs, then evals, tracing, prompt injection, caching and batch, production patterns and when to fine-tune. It opens with a whole support assistant in one annotated `support_bot.py`. A diagram opens every section; step-throughs follow one streamed reply, one RAG answer and one tool call, and there is a cost calculator and pickers for the model, the pattern and the fix. |
| [`auth-workflows-cheatsheet.html`](auth-workflows-cheatsheet.html) | Every common way to prove who is calling: API keys, sessions and cookies, passkeys, JWTs, OAuth 2, OpenID Connect, single sign-on and SAML, with the HTTP on the wire and ASP.NET Core and TypeScript code. It opens with `Program.cs`, a whole web app and API in one annotated file, and has a JWT decoder, a SameSite simulator and pickers for the method, the grant and the error you see. |
| [`system-design-cheatsheet.html`](system-design-cheatsheet.html) | What to reach for in a 45-minute system design round: the framework, the numbers, networking and data modeling, the building blocks and patterns, and 51 case studies worked through one template (diagram, scope, numbers, API, data, deep dives), from URL shorteners to AI agents. It has a glossary with hover definitions, a Must know / Common depth filter, and 26 sourced write-ups of how real systems were built. |
| [`coding-interview-cheatsheet.html`](coding-interview-cheatsheet.html) | What to reach for in a 45-minute coding round: the method, complexity budget, the C# 14 that saves minutes, data structures and the patterns behind most problems, each with a template, classic problems and traps. It opens with a model answer to Top K Frequent Elements, annotated line by line. |
| [`english-fluency-cheatsheet.html`](english-fluency-cheatsheet.html) | Grammar, sounds and structures that turn what you understand into what you can say and write, built for Vietnamese speakers at upper-intermediate level heading for C1: each card shows a pattern, the typical mistake and the fix. |
| [`failure-modes-and-fixes.html`](failure-modes-and-fixes.html) | Production bugs as a lookup table: symptom, broken/fixed diagram, .NET / React / Azure fix, and how to detect it. |

## Viewing

- **Online:** https://ngtuanloc.github.io/Claude-Cheatsheet/ — every push to `main` redeploys via the `Deploy to GitHub Pages` workflow. One-time setup: Settings → Pages → Source: **GitHub Actions**.
- **Locally:** open any `.html` file in a browser.

Fonts load from Google Fonts; everything else is inline. Light and dark themes follow the system setting and can be toggled on each page.

## Building a cheat sheet

[`kit/`](kit/) is the template the newer sheets are built from; a page built with it has `<meta name="generator" content="cheatsheet-kit …">` in its head. It holds the page engine, the build and check tools, a reference for every card, diagram and widget type ([`kit/KIT.md`](kit/KIT.md)) and a small Git sample to copy ([`kit/starter/`](kit/starter/)). It needs Python 3 and Node; `shot.py` also needs Playwright with Chromium.

```bash
cp -r kit/starter sheets/my-topic                              # then replace the content
python3 kit/build.py sheets/my-topic -o my-topic-cheatsheet.html
python3 kit/shot.py my-topic-cheatsheet.html --shots shots      # must end with "no problems found"
python3 kit/split.py dotnet-cheatsheet.html sheets/dotnet       # a built page carries its own sources
```

[`skills/cheatsheet-template/SKILL.md`](skills/cheatsheet-template/SKILL.md) is the Claude skill that runs this workflow and publishes each sheet as a claude.ai artifact. It is a copy of the skill saved in the owner's claude.ai account, which fetches this same kit from the Cheatsheet Starter artifact.
