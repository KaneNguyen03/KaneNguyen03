<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/header-dark.svg">
  <img src="assets/header-light.svg" width="100%" alt="Kane Nguyen, AI-native fullstack engineer, Ho Chi Minh City. Six of the 18 required checks on poke-life main, as they passed on pull request #44 at commit 62ed98c: lint, typecheck, unit, build, planted-defects and qa-review.">
</picture>

I build with Claude Code agents. Builder agents write the code and a separate Claude Opus 5.5 agent reviews it. On poke-life, `main` takes a merge only when CI and that reviewer both pass. Before agents, I spent three years on production teams in Vietnam, Singapore and Korea.

**[kanenguyen.com](https://kanenguyen.com)** · **[LinkedIn](https://www.linkedin.com/in/kha-nguyen-29732a209)** · **[Email](mailto:nguyenxuankha5371@gmail.com)**

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/stats-dark.svg">
  <img src="assets/stats-light.svg" width="100%" alt="Contributions, commits, pull requests and reviews over the last 12 months, the current streak, a contribution calendar and languages by commits.">
</picture>

Agents push as my account, so their commits count here. The November spike is when Moon Rabbit, the arcade and the poke-life rebuild started. A [GitHub Action](.github/workflows/profile-stats.yml) redraws these numbers every day from GitHub's API.

## How I ship with agents

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/pipeline-dark.svg">
  <img src="assets/pipeline-light.svg" width="100%" alt="A coordinator agent writes a brief. A Claude Code builder agent works in its own worktree. GitHub Actions runs lint, tests and planted bugs. A separate Opus 5.5 QA agent reviews in a fresh clone. On poke-life, the coordinator merges only on green CI plus the qa-review status. Requested changes loop back to the builder.">
</picture>

1. **Brief.** One GitHub issue, one pull request, one list of acceptance checks. A coordinator agent starts each builder and reviewer through Orca, in its own git worktree ([agent pipeline](https://github.com/KaneNguyen03/poke-life/blob/main/docs/process/agent-pipeline.md#roles-and-steps)).
2. **Build.** A Claude Code session writes the change and its tests, and hands over real command output, not a summary.
3. **CI.** Lint, types, tests and build, plus planted defects: known-bad changes taken from real reviews and my decisions. CI applies them and goes red if the tests miss one. The `pr` and `v1` tiers run as required checks on every pull request; the `db` tier, for cases that need Postgres, runs nightly and on pull requests that change code ([evals/planted](https://github.com/KaneNguyen03/poke-life/tree/main/evals/planted)).
4. **Review.** A separate Claude Opus 5.5 session reviews in a fresh clone, runs the checks again, and breaks the code on purpose to test the tests ([review skill](https://github.com/KaneNguyen03/poke-life/blob/main/.claude/skills/review-pr/SKILL.md)). Findings go back to the builder, who shows each one failing and then passing.
5. **Merge.** On poke-life, `main` requires green CI and the `qa-review` status, admins included ([rules](https://github.com/KaneNguyen03/poke-life/blob/main/AGENTS.md#rules)). Builders and reviewers never merge. The coordinator merges at the reviewed commit.

I set the rules the agents are held to, and I decide what gets built.

### What you can check

- [poke-life #44](https://github.com/KaneNguyen03/poke-life/pull/44): one full round. Review, fixes, re-review, then *Independent QA passed at 62ed98c*.
- [Moon Rabbit #255](https://github.com/KaneNguyen03/moon-rabbit-tea-garden/pull/255): a pass with one condition, a fix-up, then a second review.
- [Skill trials](https://github.com/KaneNguyen03/poke-life/blob/main/evals/skills/README.md): on two replayed pull-request tasks, Claude Code with the four project skills plus `AGENTS.md` and `CLAUDE.md` scored 10/10, and 5/10 and 7/10 without them, one run per arm.
- [Golden set](https://github.com/KaneNguyen03/retro-wasm-arcade/blob/main/evals/runs/2026-11-27/results.md): 15 arcade bug fixes graded by hidden tests. With and without my agent guidance, Opus 5.5 passed 15 of 15. The guidance, written for newer code than the cases use, doubled the cost: $8.00 against $4.09. A nine-case set made from real bugs is next.
- [Core tests](https://github.com/KaneNguyen03/moon-rabbit-tea-garden#readme): Moon Rabbit's game logic compiles without Unity, so CI runs its 1,055 tests in about two seconds.
- [QA logs](https://github.com/KaneNguyen03/poke-life/blob/main/docs/quality/README.md): every CI run's test reports and every review log go to a `qa-logs` branch that is never rewritten, because GitHub deletes run logs after 90 days. Test results are also grouped by feature in an Allure report ([#41](https://github.com/KaneNguyen03/poke-life/pull/41)). Live-scenario videos can be attached to that report since [#45](https://github.com/KaneNguyen03/poke-life/pull/45), merged on 4 Dec 2026.

## AI projects

Five AI projects I am building in the open; none has a public demo yet.

- **[Countersign Desk](https://github.com/KaneNguyen03/countersign-desk)**. A ticket-triage agent for a made-up tea shop that may act only through its own MCP server. So far the server: 13 tools, each call checked against a table of roles, and a page where a person signs exactly the proposal that will run ([MCP server](https://github.com/KaneNguyen03/countersign-desk/blob/main/docs/mcp.md)). Building; an agent's sign-in is in review.
- **[Contact Sheet](https://github.com/KaneNguyen03/contact-sheet)**. Search over 4,000 openly licensed street-food photos by words, by a photo or both, with answers that cite them. So far: a golden set of queries, an eval harness with committed results for two baselines, and a page for labelling by hand ([results](https://github.com/KaneNguyen03/contact-sheet/blob/main/docs/evals/results.md)). Building; no search method yet.
- **[Fair Copy](https://github.com/KaneNguyen03/fair-copy)**. Reads invoices and receipts into validated data and sends doubtful fields to a person. So far: a schema with readers for the numbers and dates of four countries, and a generator of papers with exact truth, Vietnamese VAT invoices among them ([generator](https://github.com/KaneNguyen03/fair-copy/blob/main/docs/generator.md)). Building; no accuracy figure yet.
- **[Bantam SQL](https://github.com/KaneNguyen03/bantam-sql)**. A small open-weights model fine-tuned to write SQL, measured against frontier models on accuracy, latency and cost. So far: the approved [plan](https://github.com/KaneNguyen03/bantam-sql/blob/main/docs/plan.md), CI and design mock-ups. Just begun.
- **[Kickout Lane](https://github.com/KaneNguyen03/kickout-lane)**. A visual inspection line in the browser that passes, fails or holds each part and says why. Just begun: the repository holds its README and licence.

## Projects

- **[Neon Arcade](https://arcade.tropicalphim.com)**. A free game hub that runs in the browser, with online play in some of its games. Rust compiled to WebAssembly on macroquad, on Cloudflare Pages with a Workers API. [Source](https://github.com/KaneNguyen03/retro-wasm-arcade) · [merged PRs](https://github.com/KaneNguyen03/retro-wasm-arcade/pulls?q=is%3Apr+is%3Amerged)
- **[Moon Rabbit Tea Garden](https://github.com/KaneNguyen03/moon-rabbit-tea-garden)**. A cozy idle game for phones in Unity 6 and C#, in Vietnamese and English. [Play the web build](https://kanenguyen03.github.io/moon-rabbit-tea-garden/) · [merged PRs](https://github.com/KaneNguyen03/moon-rabbit-tea-garden/pulls?q=is%3Apr+is%3Amerged)
- **[poke-life v2](https://github.com/KaneNguyen03/poke-life)**. Poke bowl ordering with live calorie and price totals, rebuilt one pull request at a time on NestJS, React 19 and Postgres. The harness above lives here. [merged PRs](https://github.com/KaneNguyen03/poke-life/pulls?q=is%3Apr+is%3Amerged)
- **macroquad text fix**. A font atlas that grew mid-frame deleted a texture that queued text still used. [Issue #1088](https://github.com/not-fl3/macroquad/issues/1088) · [fix #1089](https://github.com/not-fl3/macroquad/pull/1089), open for review.

## Stack

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/stack-dark.svg">
  <img src="assets/stack-light.svg" width="100%" alt="Agents and QA: Claude Code, Opus 5.5, Orca worktrees, skills, planted-defect evals, golden sets, gitleaks. Languages: TypeScript, JavaScript, C#, Rust, Go, Python, Shell. Frontend: React, Next.js, React Query, Zustand, Tailwind, HTML5 Canvas. Backend and data: NestJS, GraphQL, WebSockets, REST, PostgreSQL, MongoDB, Redis. Cloud and DevOps: AWS (SAA-C03), Docker, Nginx, Cloudflare, GitHub Actions, Grafana, Prometheus. Games: Unity 6, C#, macroquad, Rust, WebAssembly, WebGPU.">
</picture>

## Experience

- **Bizzi**, Software Engineer (Fullstack), Nov 2025 to Nov 2026. An AP automation platform that processes 4M+ e-invoices a month. Report exports moved to streaming and chunked processing: 45 minutes down to 5 for 1M+ record datasets. Built the 3-Way Matching screen AP teams use before they approve a payment.
- **Cigro**, Software Engineer (Fullstack), Aug 2025 to Nov 2025. A real-time chat and video backend for EveryTalk on NestJS, WebSockets and Sendbird.
- **FSoft**, Frontend Engineering Intern, Dec 2023 to Jun 2024. Enterprise modules in React and React Query.
- **Axpara**, Frontend Engineer, Sep 2022 to Nov 2023. An image annotation workspace in React 18 and Canvas, with sub-50ms interaction on high-resolution blueprints.

[AWS Certified Solutions Architect – Associate (SAA-C03)](https://www.credly.com/badges/4169d8df-6e83-41ed-a9c4-9a5246bfc991/public_url), Nov 2026. Bachelor of Software Engineering, FPT University, with honors. MSE at FSB, in progress.

<sub>Every image here is an SVG in <a href="assets">assets</a>, drawn by <a href="assets/src/build.py">build.py</a>. The stats come from GitHub's own API. No third-party widgets.</sub>
