<p align="center">
  <img src="assets/banner.svg" alt="Synaploom — Adaptive Intelligence Infrastructure" width="100%">
</p>
<p align="center">
  <img src="assets/status.svg" alt="Experimental; Python 3.11+; Apache 2.0; Open Source" width="660">
</p>
<p align="center"><strong>Any model. Any tool. Any domain.</strong></p>

Synaploom is an early-stage open-source research and engineering project exploring how AI systems can reconfigure their execution plans, preserve verified work, and eventually learn transferable capabilities without mixing project identities.

> Status: experimental scaffold. The included proof of concept is a deterministic capability planner with failure recovery. No LLM providers, plugins, persistent memory, security sandbox, autonomous learning or measured AI performance improvements are implemented yet.

## The vision

<p align="center"><img src="assets/architecture.svg" alt="Proposed architecture: unify, adapt, recover, learn" width="100%"></p>

| Unify | Adapt | Recover | Learn |
| :--- | :--- | :--- | :--- |
| Models, agents, tools and skills | Compose execution plans | Preserve verified work | Test transferable capabilities |
| Planned | Deterministic prototype | Deterministic prototype | Planned |

## Why this project exists

AI agents can generate useful work, but tool failures, context loss, incompatible skills and changing requirements can force them to repeat work. Synaploom investigates whether typed capabilities, explicit constraints and evidence-backed replanning can improve reliability and efficiency. It does not claim to be the first adaptive agent runtime; its proposed advantage must be measured against existing alternatives.

## Quick start

Python 3.11 or later; no external dependencies or API keys.

```sh
git clone https://github.com/enricogaetanoo-wq/Synaploom.git
cd Synaploom
python -m synaploom
python -m unittest discover -s tests -v
```

The demonstration analyzes a small synthetic dataset. Its preferred aggregation tool fails deliberately. The planner searches the remaining capabilities, retains normalized records, and uses a different two-step computation. The result is independently checked against the source data. The cost units are illustrative and are not tokens or currency.

## Long-term goals (not yet implemented)

- Adaptive execution graphs and verified recovery across model and tool failures.
- Model-independent collaboration, up to five concurrent workers when useful.
- Installable skills, MCP tools, agent adapters and multimodal artifacts.
- Project-local identities, private memory, and controlled sharing of validated methods.
- Resource-aware planning, deterministic fast paths and transparent benchmarks.
- A local-first workspace spanning software, science, data, creative media, business and other domains.

## Project documents

- [Architecture](docs/ARCHITECTURE.md)
- [Research and evaluation](docs/RESEARCH.md)
- [Roadmap](docs/ROADMAP.md)
- [Security](SECURITY.md)
- [Contributing](CONTRIBUTING.md)
- [Agent development guidelines](AGENTS.md)

## License

Apache License 2.0. Third-party integrations must be reviewed for license compatibility and provider terms before inclusion.

<p align="center"><strong>Build intelligence that adapts — and prove that it works.</strong></p>
