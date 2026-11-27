# Research and evaluation plan

## Related work to investigate

These are starting points, not an exhaustive novelty or patent review. No competing software has been benchmarked in this repository.

- [LangGraph](https://github.com/langchain-ai/langgraph): graph-based agent execution and persistence.
- [Temporal](https://github.com/temporalio/temporal): durable workflow execution.
- [LiteLLM](https://github.com/BerriAI/litellm): provider abstraction and routing.
- [Pydantic AI](https://github.com/pydantic/pydantic-ai): typed agent orchestration.
- [Agent Skills](https://agentskills.io/): portable skill format.
- [Model Context Protocol](https://modelcontextprotocol.io/): tool and resource interoperability.

Research question: can evidence-backed capability composition and partial replanning produce a measurable advantage beyond static fallback and ordinary agent-driven replanning, including on unseen tasks and across domains?

## First benchmark (planned)

Build synthetic tasks in at least three domains: structured data, software/automation, and document or scientific computation. Include unavailable tools, invalid outputs, incompatible schemas, changed permissions and interrupted runs. Use only synthetic data at first. Hold back tasks and failure combinations from optimization.

Compare the same tools and models under equal budgets using: (A) a single agent with retries, (B) static fallback, (C) an agent that can replan using tool descriptions, (D) Synaploom's constrained graph repair. Run multiple seeds for stochastic components. Report all attempted tasks and failures.

Measure success against independent acceptance checks, total cost (including planning, failed calls and verification), latency, repeated work, policy violations and unknown results. Report learning and local compute costs separately and in aggregate. Publish raw traces with secrets removed and scripts that reproduce the experiments.

Provisional targets, not measured claims: at least 20 percentage points improvement in recovery or 20% cost savings at comparable quality on suitable held-out tasks; no observed cross-project leaks in adversarial isolation tests; no material degradation on clean tasks. Reconsider the project if a simpler baseline matches the results.

## Current evidence

Only a small deterministic demonstration and unit tests are included. They establish basic behavior on synthetic input, not AI performance, market demand or worldwide novelty.
