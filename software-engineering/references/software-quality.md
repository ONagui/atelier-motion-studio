# Software Quality Checklist

## Software product engineering

- [ ] User roles, journeys, scope, and observable acceptance criteria are explicit.
- [ ] Existing repository and baseline tests/build were inspected before edits; existing failures are recorded.
- [ ] Core journeys work end-to-end in the running application, not only in a mockup or disconnected frontend.
- [ ] Domain calculations, financial metrics, date ranges, currency, rounding, and empty/boundary cases match approved examples.
- [ ] Data model, migrations, constraints, ownership, retention, and backup/restore approach are documented.
- [ ] Authentication and server-side authorization are checked for every protected operation and role; denied access is tested.
- [ ] Input validation, output encoding, safe database access, session/cookie handling, secrets, errors, and dependency risks are reviewed.
- [ ] No real secrets or sensitive user/company data are committed or exposed in logs/client code.
- [ ] Loading, empty, success, validation, permission-denied, network-error, and recovery states are usable.
- [ ] Responsive layouts, keyboard operation, focus, labels, contrast, and reduced motion are reviewed.
- [ ] Unit/integration/end-to-end tests run where applicable; exact commands and outcomes are recorded.
- [ ] Production build/startup is checked; no unresolved critical console/server errors.
- [ ] Deployment target, domain/TLS, environment variables, database, backup, rollback, and cost/ownership are addressed.
- [ ] Live deployment is claimed only after publication and verification of the actual URL and critical journeys.
- [ ] README/setup/run/test/build/deploy instructions reproduce the delivered state.
