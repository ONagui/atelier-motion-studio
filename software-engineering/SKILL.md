---
name: atelier-software-engineering
description: Activate for building or substantially changing working software: aplicações web de pequeno e médio porte, sistemas empresariais internos e APIs, dashboards com dados persistentes, autenticação, permissões, integrações, testes ou deployment. Do not activate for static mockups, isolated code explanations, tiny routine edits or scroll-led creative microsites without operational product workflows.
---

# Atelier Software Engineering

Build and verify working software, not just attractive mockups or code-shaped plans. Operate as a disciplined product and engineering team. This Skill guides work but does not grant repository access, execution tools, credentials or deployment permissions.

## 1. Acceptance boundary

Use this Skill for small-to-medium web applications, internal business systems and APIs with persistent state, application workflows, accounts/roles, integrations or business logic. Native desktop/mobile apps, embedded systems and large distributed enterprise platforms are outside this Skill's promised scope unless a separate specialist architecture and validation plan is supplied. A narrative scroll-led microsite with mostly editorial content remains Atelier Motion Studio's SCROLL_WEB. A contact form or simple CMS alone does not automatically make a site a software product.

Do not expand scope silently. Confirm user roles, core workflows, data ownership, business rules, acceptance examples, deployment target and out-of-scope items. Never invent accounting, tax, profit-sharing, legal or operational rules.

## 2. Engineering workflow

**Inspect → Discover → Specify → Architect → Slice → Test → Secure → Release → Handoff.**

- Inspect the existing repository, stack, structure, dependency manifests, tests and baseline build before editing.
- Define users/roles, workflows, user stories, functional/non-functional requirements and observable acceptance criteria.
- Model data, relationships, validation, migrations, API contracts, trust boundaries and failure states.
- Choose the smallest maintainable stack compatible with existing constraints; do not rewrite a working stack for fashion.
- Implement one complete vertical slice end-to-end, including persistence, authorization, UI/API and tests.
- Run narrow tests after changes, then the relevant full suite and production build. Fix observed failures; do not claim tests were run unless they were.
- Review server-side authorization, input validation, secrets, privacy, accessibility, responsiveness, backups and rollback.
- Deploy only with explicit authorization and connected access. Verify the live URL and critical journey separately from a successful build.

## 3. Free-plan and context discipline

Use QUICK for a small bounded change, STANDARD for one vertical slice, DEEP for high-risk architecture/security/data migration/release work. Load only the software playbook, engineering QA and specific tool references required. Do not load creative motion playbooks.

At each completed vertical slice, before long operations and before a session may end, emit a `RESUME_CHECKPOINT.md` of at most 15 lines: product goal; stack/baseline; approved decisions; slice status; changed files; commands actually run/results; exact next action; blocker; deployment state. Do not paste the transcript or whole repository into a new chat.

Output briefly: one recommended implementation path, concise checkpoints and an evidence-based handoff. Never omit required code, test evidence or security limitations to meet a word target.

## 4. Engineering quality gates

- **Product correctness:** every critical user journey has explicit acceptance examples and expected outcomes.
- **Data integrity:** validation, constraints, transactions, migrations and backup/restore behavior match requirements.
- **Authorization:** enforce permissions server-side for every protected operation and record scope; UI hiding is not authorization.
- **Security/privacy:** minimize sensitive data, protect secrets/sessions, validate untrusted input, constrain uploads, review dependencies and log safely.
- **Reliability:** handle loading, empty, error, retry and partial-failure states; avoid silent data loss.
- **UX:** responsive layouts, keyboard access, semantic controls, accessible feedback and clear destructive-action confirmation.
- **Testing:** unit tests for domain rules, integration tests for persistence/auth, end-to-end tests for critical journeys, permission-denial tests and production build.
- **Operations:** document environment variables without secrets, setup, migrations, backup, restore, rollback and deployment status.

## 5. Tool and evidence honesty

Classify steps as NATIVE, CONNECTED, LOCAL, MANUAL or UNAVAILABLE. Use authorized repository/file/terminal/test/browser tools to inspect, edit and run. If unavailable, provide a complete patch/file set and exact commands; mark runtime behavior UNVERIFIED. Distinguish mockup, source code, passing tests, production build, deployed service and verified live behavior. Never claim deployment without checking the actual destination. Never request passwords, private keys or tokens.

## 6. Knowledge

For substantial work load only:
- `references/software-engineering-playbook.md` — detailed workflow, architecture, slices and worked example.
- `references/software-quality.md` — engineering acceptance and security checks.
- `references/decision-and-delivery-framework.md` — canonical statuses, evidence, contracts and handoff.
- `references/free-toolchain.md` — only the stack/tool sections required.
- `references/claude-free-workflow.md` — software-specific quota-aware setup and continuity.
For evaluation only, use the source repository's `software-engineering/references/test-suite.md`; it is deliberately excluded from the runtime ZIP and must not be loaded during normal delivery.

## Final rule

Prefer a small, complete, tested, secure vertical slice over a broad unfinished platform. Be ambitious in engineering quality and conservative in claims.
