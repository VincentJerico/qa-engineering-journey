<h1>
<picture>
  <source media="(prefers-color-scheme: dark)" srcset=".github/assets/banner-dark.svg" />
  <img alt="QA Engineering Journey: Manual testing to CI, across 9 areas, each run against a live app" src=".github/assets/banner-light.svg" width="100%" />
</picture>
</h1>

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/readme-feathers-dark.svg">
    <img src="assets/readme-feathers-light.svg" width="900" alt="Feathers drifting down, drawn in the viewer's theme ink">
  </picture>
</p>

<p align="center"><em>Icarus flew too close to the sun. I fly too close to the edge case.</em></p>

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/readme-badges-dark.svg">
    <img src="assets/readme-badges-light.svg" alt="91 manual cases · 108 automated tests · 9 areas done · 2 bug reports">
  </picture>
</p>

<p align="center">
  <a href="https://github.com/VincentJerico/qa-engineering-journey/actions/workflows/ci.yml">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="https://img.shields.io/github/actions/workflow/status/VincentJerico/qa-engineering-journey/ci.yml?label=CI&color=e6edf3&labelColor=30363d&style=flat-square">
      <img src="https://img.shields.io/github/actions/workflow/status/VincentJerico/qa-engineering-journey/ci.yml?label=CI&color=1f2328&labelColor=d0d7de&style=flat-square" alt="CI status">
    </picture>
  </a>
  <a href="LICENSE">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="https://img.shields.io/badge/license-MIT-e6edf3?style=flat-square&labelColor=30363d">
      <img src="https://img.shields.io/badge/license-MIT-1f2328?style=flat-square&labelColor=d0d7de" alt="MIT license">
    </picture>
  </a>
</p>

> **Browsable version:** <https://vincentjerico.github.io/qa-engineering-journey/>. It's the same portfolio as a site, and every claim there links back to its file in this repository.

<sub>QA portfolio: **01 journey** · [02 framework](https://github.com/VincentJerico/playwright-framework-template) · [03 api](https://github.com/VincentJerico/api-testing-framework) · [04 taskflow](https://github.com/VincentJerico/taskflow-under-test) · [05 accessibility](https://github.com/VincentJerico/accessibility-testing) · [06 security](https://github.com/VincentJerico/security-testing) · [07 performance](https://github.com/VincentJerico/performance-testing) · [playwright-ci](https://github.com/VincentJerico/playwright-ci) · [live site](https://vincentjerico.vercel.app) · [profile](https://github.com/VincentJerico)</sub>

My QA learning and portfolio repository. It covers manual testing, test design, API testing, UI and API automation, SQL, performance, security, AI testing and CI/CD.

All 9 practice areas are done. Each one went through the same steps. I wrote a plan and test cases, ran them against a live app, reported the results and any defects, automated what was worth automating, and added it to CI.

## Highlights

- Two manual test cycles against live apps. [SauceDemo](01-manual-testing/test-plans/TP-001-saucedemo.md) had 47 cases and 2 bugs found. [The Internet](01-manual-testing/test-plans/TP-002-the-internet.md) had 44 cases.
- API testing of [Restful-Booker](03-api-testing/documentation/TP-003-restful-booker.md), with 17 scenarios, a [Postman collection](03-api-testing/collections/) and 5 notes on the API's design.
- 108 automated tests. There are 91 [Playwright UI](04-automation/ui/) tests across 2 apps and 17 [Playwright API](04-automation/api/) tests, and each one maps to a manual case ID and carries that case's priority as a tag, so `npm run test:high` runs the 59 High-priority cases. The UI suite injects page objects as fixtures, logs in once per run and reuses the session, and fails CI on any test that only passes on a retry.
- A [CI pipeline](.github/workflows/ci.yml) that runs on every PR and every push to `main`, and nightly on Chromium, Firefox and WebKit. It runs the UI and API suites, the traceability gate, the AI evals and the SQL checks, compiles the k6 scripts, and ends in one **All gates** check with a results table. See [09-ci-cd](09-ci-cd/).
- A [traceability matrix](TRACEABILITY.md) that links all 108 written cases (91 manual UI cases and 17 API scenarios) to the automated tests that cover them. A CI gate regenerates it and fails if a test has no case, points at a case that doesn't exist, or a case loses its test. A self-test proves the gate can fail. See [09-ci-cd/traceability](09-ci-cd/traceability/).
- Two bug reports. [BUG-001](01-manual-testing/bug-reports/BUG-001-problem-user-identical-images.md) covers identical product images, and [BUG-002](01-manual-testing/bug-reports/BUG-002-empty-cart-checkout.md) covers an empty cart that checks out as a $0 order.

## Areas

| Area | Status | What's inside |
|------|--------|---------------|
| [01 · Manual testing](01-manual-testing/) | Done | 2 plans, 91 cases, 2 execution reports, 2 bug reports, 2 checklists |
| [02 · Test design](02-test-design/) | Done | Worked examples of EP, BVA, decision tables, state transition |
| [03 · API testing](03-api-testing/) | Done | Plan, 17 scenarios, API reference, Postman collection, execution report |
| [04 · Automation](04-automation/) | Done | 91 UI + 17 API Playwright tests, in CI |
| [05 · SQL testing](05-sql-testing/) | Done | SQLite sample DB, 8 data-validation checks, analytics queries, execution report |
| [06 · Performance testing](06-performance-testing/) | Done | k6 smoke/load/stress vs Restful-Booker, execution report |
| [07 · Security testing](07-security-testing/) | Done | OWASP-oriented checklist, 15 checks, live execution report |
| [08 · AI testing](08-ai-testing/) | Done | Runnable LLM eval harness (6 evals: classification, extraction, safety, schema) |
| [09 · CI/CD](09-ci-cd/) | Done | GitHub Actions: sanity, UI (Chromium on every PR, plus Firefox and WebKit nightly), API, traceability, AI evals, SQL checks, k6 compile, one All gates check. Generated [traceability matrix](TRACEABILITY.md) |
| [Projects](10-projects/) | Done | The brief for TaskFlow, the app I built to test |
| [notes/](notes/) · [daily-log/](daily-log/) | Reference | Study notes by topic, and a learning log from September 2026 |

How a manual case becomes an automated test, and the checks to run before a PR: [CONTRIBUTING.md](CONTRIBUTING.md).

## Related projects

Each of these repositories goes deeper on one skill.

- [taskflow-under-test](https://github.com/VincentJerico/taskflow-under-test) is a small
  task-manager app I built to test, with unit, API and E2E suites and planted bugs the suite has to
  catch.
- [playwright-framework-template](https://github.com/VincentJerico/playwright-framework-template)
  is a reusable Playwright and TypeScript starter with fixtures, page objects and cross-browser CI.
- [api-testing-framework](https://github.com/VincentJerico/api-testing-framework) has typed API
  tests on Playwright's request API, with Zod schema checks and automatic cleanup.
- [accessibility-testing](https://github.com/VincentJerico/accessibility-testing) checks SauceDemo
  against WCAG 2.2 AA with axe-core and a keyboard audit. The scan passed; the audit found 7 failures.
- [security-testing](https://github.com/VincentJerico/security-testing) runs defensive checks against
  OWASP Juice Shop in Docker: headers, cookies, a ZAP baseline and a dependency scan.
- [performance-testing](https://github.com/VincentJerico/performance-testing) load tests TaskFlow with
  k6. It found that logins stalled every other request, which is now fixed and gated.
- [playwright-ci](https://github.com/VincentJerico/playwright-ci) is the reusable GitHub Actions
  pipeline that runs the Playwright suites in four of these repos, this one included.

## Running the automated tests

```bash
# UI tests (SauceDemo + The Internet)
cd 04-automation/ui && npm install && npm run install:browsers && npm test

# API tests (Restful-Booker)
cd 04-automation/api && npm install && npm test
```

The SQL checks, k6 scripts and AI evals each have a run block in their area README:
[05-sql-testing](05-sql-testing/), [06-performance-testing](06-performance-testing/),
[08-ai-testing](08-ai-testing/).

## Tech stack

Playwright and TypeScript, Postman, k6, SQLite, Node (for the eval harness), GitHub Actions and Markdown.

---

<p align="center">
  <a href="mailto:vincentjericoalcuran@gmail.com">vincentjericoalcuran@gmail.com</a> ·
  <a href="https://github.com/VincentJerico">github.com/VincentJerico</a> ·
  <a href="https://github.com/VincentJerico/VincentJerico">profile</a>
</p>