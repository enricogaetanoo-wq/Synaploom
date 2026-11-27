# Development guidelines for AI coding agents

Read README.md, docs/ARCHITECTURE.md, docs/RESEARCH.md, docs/ROADMAP.md and SECURITY.md before proposing changes.

- Preserve the domain-neutral core. No special-case web design, data or creative logic in the planner.
- Keep the initial demo dependency-free; justify every new dependency and review licensing.
- Write tests first for new behavioral claims; use synthetic inputs and independent verifiers.
- Never claim features, benchmarks, security or novelty that have not been verified. Report exact commands and outcomes, including failures.
- Do not add credentials, private data, unrestricted shell execution, automatic external writes or autonomous self-modification.
- Do not replace the project with a generic agent framework or build a UI before benchmarking the core.
- Separate executable capabilities, project identity, evidence and learned methods. Treat untrusted tools and skills as data until isolated and authorized.
- Prefer small reviewed changes. Update architecture and roadmap alongside implementation.

Next task: build a small reproducible benchmark harness with static fallback and dynamic replanning baselines, then evaluate actual behavior. Run `python -m unittest discover -s tests -v` and `python -m synaploom` before reporting completion.
