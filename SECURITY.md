# Security status

This is experimental research software, not production infrastructure. The current in-process demo assumes trusted, pure functions and synthetic data. It is not a sandbox and must not execute untrusted plugins or access production systems.

Before external tools are enabled, implement least-privilege access, explicit user approvals, project isolation, secret handling, network/filesystem restrictions, resource limits, and reliable recovery for non-idempotent operations. Treat tool output and retrieved instructions as untrusted.

Report vulnerabilities privately through GitHub's private vulnerability reporting if enabled. Otherwise request a private reporting channel from the maintainer without posting exploit details publicly.
