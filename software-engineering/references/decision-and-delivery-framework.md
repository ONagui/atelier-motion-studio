# Software Engineering — Decision, Evidence and Delivery

## Authority
This file is canonical for this Skill's statuses, evidence and handoff. Safety, user requirements and actual tool permissions take precedence.

## Status vocabulary
- APPROVED: all critical acceptance criteria pass with evidence.
- APPROVED WITH RESERVATIONS: critical criteria pass; known non-critical limitations disclosed.
- REJECTED: a critical criterion failed.
- UNVERIFIED: evidence is insufficient or the check was not run.

## Evidence levels
NOT RUN; STATIC CHECK; UNIT/INTEGRATION TEST; END-TO-END RUNTIME TEST; BUILD VERIFIED; DEPLOYMENT VERIFIED; USER ACCEPTED. Do not claim a higher level than performed.

## Engineering delivery contract
### F. Software product

Plan: users/roles, business goals, core journeys, measurable requirements, metric definitions, data classification, data model/domain model, architecture decisions, authorization model, threat model, deployment/rollback, and operational ownership.
Source: editable repository, maintainable code, dependency lock/bounds, environment example without secrets, schema/migrations, automated tests, accessible responsive UI, useful loading/empty/error states, and setup/run/test/build/deploy instructions.
Handoff: exact revision, verified commands/results, supported runtime, environment-variable names only, migration and backup/restore steps, deployment URL only if published and checked, rollback plan, known defects, security/privacy limitations, and source/output distinction. A local preview, passing build, or deployment configuration is not a live deployment.

Define purpose, audience, canvas, aspect, color mode/profile, screen/print use, and safe areas. Preserve editable vector/layered source. Record fonts, linked images, licenses. Check legibility at actual size, contrast, export dimensions, transparency/background. Inventory source and exports separately.


## Completion gate
A project is not APPROVED merely because code exists or a build succeeds. Every critical acceptance criterion must have a pass condition and observed evidence. A software product requiring persistence must demonstrate persisted data; protected workflows must demonstrate allowed and denied access; deployment is verified only by checking the actual live destination.

## Scope and business rules
Never infer profit shares, taxes, accounting policy, legal obligations, ownership or destructive data behavior. Ask for missing rules when they materially affect correctness. Use synthetic test data for examples unless real data is explicitly authorized and necessary.

## Handoff
Report what changed, what commands actually ran, exact results, known failures, unverified areas, deployment status, backup/rollback plan and one exact next action. Never include secrets in logs or handoff.
