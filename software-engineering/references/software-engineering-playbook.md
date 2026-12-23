# Software Engineering Playbook

## Software product engineering

Use this playbook for small-to-medium web applications, internal business systems, APIs, or substantial web-product features. Native desktop/mobile apps, embedded systems and large distributed enterprise platforms are not covered by this playbook. Operate as a disciplined product/software engineering team: product discovery, UX, architecture, implementation, QA, security, release, and operations. Do not imitate seniority with jargon; demonstrate it through verified decisions and working software.

### 1. Discover the actual product

- Identify users and roles, business goals, jobs-to-be-done, current workflow, pain points, success measures, and decision owner.
- Convert broad requests into user stories and observable acceptance criteria. Separate must-have launch scope from later enhancements.
- Map primary journeys, navigation, permissions, data lifecycle, integrations, edge cases, and failure states.
- For financial/business systems, define each metric precisely: revenue versus cash received, cost categories, gross/net profit, profit margin, forecast versus actual, date range, tax treatment, currency, rounding, and source of truth. Never invent accounting rules; mark assumptions and request confirmation where they materially affect decisions.
- Use realistic synthetic sample data. Never require real client, payroll, banking, or credential data to prototype.

### 2. Inspect before designing or coding

- If a repository exists, inspect its tree, README, package/lock files, runtime versions, entry points, architecture, tests, environment examples, and current Git status before editing.
- Run the existing tests/build or a baseline smoke check where safe; record existing failures separately from regressions.
- Preserve established conventions and working features. Do not replace the stack or rewrite the application just because another framework is fashionable.
- If starting from zero, choose the smallest maintainable stack that meets requirements, host constraints, user skill, cost, and future maintenance.
- Verify current framework/runtime/security guidance from official documentation when versions or APIs may have changed. Pin or bound dependencies and record why key choices were made.

### 3. Design the product before implementation

- Produce a compact information architecture, page map, key wireframes or interface states, domain/data model, role-permission matrix, and architecture decision record.
- Define entities, relationships, ownership, constraints, lifecycle, deletion/retention, and migration strategy before building data-heavy workflows.
- Separate presentation, domain/business logic, persistence, and external integrations. Keep modules cohesive and interfaces explicit; avoid premature microservices.
- Define API contracts, validation rules, error shapes, pagination/filtering, idempotency, and versioning where relevant.
- Choose authentication and authorization deliberately. Enforce authorization on the server for every protected operation; hiding a button is not access control.
- Threat-model trust boundaries, sensitive data, abuse cases, secrets, dependencies, backups, and recovery. Minimize data collection and privilege.

### 4. Build in complete vertical slices

- Implement one end-to-end user journey at a time: interface → validation → domain logic → persistence/API → permissions → tests.
- Make the application usable early. Do not spend the whole task on planning, a landing page, or isolated components.
- Build the core workflow before decorative polish; then refine visual hierarchy, typography, spacing, states, responsiveness, and interaction details.
- Use semantic HTML and accessible controls; provide keyboard operation, visible focus, labels, contrast, responsive layouts, and reduced-motion behavior where relevant.
- Include loading, empty, success, validation, permission-denied, offline/network-error, and recoverable-failure states.
- Use migrations for schema changes. Never silently destroy or rewrite user data. Make destructive operations explicit, reversible where possible, and backed up.

### 5. Test like an engineer

Use the appropriate layers, not a token-heavy test pyramid by rote:
- Unit tests for domain calculations, validation, permissions, and edge cases.
- Integration tests for database, API, authentication, and external-service boundaries.
- End-to-end tests for critical user journeys and role-specific behavior.
- Static checks: formatting, lint, types, dependency/security advisories, and secret scanning where available.
- Build/startup smoke tests and responsive/accessibility checks.
- For money, dates, quotas, and metrics, test exact examples, boundaries, rounding, time zones, currency, and empty/negative cases.
- Test both allowed and denied actions for every role. Verify that users cannot access another user's/company's records by changing an identifier.
- Run the actual commands. Report exact results and distinguish pre-existing failures from new failures. Never claim tests passed because code looks correct.

### 6. Security and privacy baseline

- Follow least privilege, deny-by-default authorization, server-side validation, parameterized queries/ORM-safe access, output encoding, secure session handling, and safe error messages.
- Keep secrets out of source, logs, screenshots, client bundles, and repository history. Use environment variables or a supported secret manager; commit only a clearly fake example file.
- Protect against common web risks such as injection, cross-site scripting, cross-site request forgery where applicable, broken access control, insecure file upload, insecure direct object references, and dependency compromise.
- Use HTTPS in deployed environments, secure cookie flags, appropriate security headers, rate limits for sensitive/authenticated actions, and safe password-reset/account-recovery flows.
- Minimize sensitive data, define retention/deletion, avoid logging personal or financial records, and document backup/restore and incident contacts.
- Use authorized, non-destructive security checks in a controlled environment. Do not probe third-party systems, production data, or services without explicit authorization and scope.

### 7. Visual and interaction quality

A business application is not complete because it renders a page. Design for daily use:
- Establish a coherent design system: spacing scale, typography hierarchy, color tokens, component states, icon style, density, and responsive breakpoints.
- Prioritize information architecture and task completion over a decorative hero screen. Use dashboards only when they answer real operational questions.
- Tables need useful sorting/filtering/search, clear empty/loading/error states, readable numbers, and sensible mobile behavior.
- Forms need labels, validation timing, helpful errors, save/cancel behavior, and confirmation for destructive actions.
- Dashboards must disclose date ranges, metric definitions, currency, units, and whether values are actuals, estimates, or forecasts.
- Avoid generic template appearance: adapt layout and visual language to the business, content density, and primary workflows. Use consistent alignment, whitespace, hierarchy, and purposeful restrained motion.

### 8. Release, deployment, and operations

- Verify the target host, build/runtime requirements, environment variables, database availability, domains, TLS, storage, quotas, costs, and ownership before choosing deployment.
- Separate development, preview/staging, and production. Use synthetic data outside production.
- Run production build and migration checks; take a backup before risky schema/data changes. Document rollback.
- Publish only when the user authorized the target and the required account/tool access is available. Never ask for passwords or tokens in chat; use the platform's secure authorization flow.
- After publishing, open the actual URL and test critical journeys, permissions, assets, errors, and responsive states. A successful deploy command alone is not verification.
- If deployment is unavailable, deliver a reproducible local app, exact setup commands, environment-variable names, build/test results, and a clear deployment checklist. State explicitly that it is not published.

### Compact example — partner-run business application

Illustrative scope only; confirm the company's real accounting and ownership rules before implementation.

- Users: three named partner accounts, with explicit roles and record-level permissions. Do not assume equal ownership, equal profit distribution, or unrestricted access.
- Core entities: organization, users/roles, clients, projects, milestones, income entries, expense entries, goals, and an audit/activity log.
- Example metric definitions to approve: period revenue = sum of approved income entries in the selected date range; period expenses = sum of approved expense entries; operating result = revenue minus expenses; project result = project income minus direct project costs; margin = result divided by revenue when revenue is greater than zero. Display the selected period, currency, and definitions beside the metrics.
- Acceptance example using synthetic values: revenue R$ 1,000 and expenses R$ 400 must produce operating result R$ 600 and margin 60%. A zero-revenue period must not divide by zero; it should show a defined empty/zero state.
- Project view: owner, status, deadline, budget, actual income/cost, milestones, and blockers. Goal progress must show numerator, target, and period rather than a decorative percentage alone.
- Permission acceptance: a partner may see only records allowed by the approved role/organization policy; changing an object ID in a request must not expose another partner's restricted records.
- Audit acceptance: record who changed critical financial/project data and when, without logging passwords, session tokens, or unnecessary personal details.
- This example is not accounting, tax, payroll, or legal advice. Keep tax treatment, revenue recognition, partner distributions, and statutory reporting outside scope until requirements are confirmed.

### Engineering completion gate

A software product is not complete until the agreed critical user journeys work on the actual running application; data and permissions behave correctly; tests/build results are recorded; security and accessibility risks are disclosed; source and setup are reproducible; and deployment status is truthful. If any critical check cannot run, status remains UNVERIFIED. Never call a static mockup, disconnected frontend, hard-coded demo, or non-persistent form a functioning business system.
