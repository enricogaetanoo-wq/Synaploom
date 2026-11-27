# Architecture proposal

## Hypothesis

A typed, evidence-driven execution graph can preserve useful work and discover alternative capability combinations after failures, while respecting a mission's identity, permissions and budget. Whether this provides a material benefit over established agent runtimes is an open empirical question.

## Proposed layers

1. Mission: explicit goals, constraints, acceptance criteria and budget.
2. Identity and policy: user, organization, client, project and temporary context; deny cross-project access by default. Rules cannot be relaxed by an agent.
3. Capability registry: input/output schemas, dependencies, model/tool versions, required permissions, estimated costs, verifiers and known limitations.
4. Planner: builds a candidate graph, checks feasibility, ranks by measured reliability and cost, and replans after failures. Unknown capabilities are not assumed compatible.
5. Execution: bounded concurrent workers, local or cloud model adapters, tool isolation, cancellation, durable checkpoints and idempotency for side effects.
6. Artifacts: typed references to text, data, images, audio, video, 3D, code, documents, simulations or external state. Include provenance, version and ownership.
7. Evidence: independent checks and explicit passed/failed/unknown states; unknown is not success.
8. Learning: propose generalized methods from observed work; test on held-out tasks before promotion; support invalidation and rollback. Never automatically transfer private identity or raw customer material.
9. Observability: record actual model usage, cache, tool costs, errors, retries, latency and learning overhead.
10. Studio: optional desktop/workspace visualization of real execution state, not decorative agents.

## Current implementation

The experimental planner searches a finite graph of available artifact types using positive synthetic costs. Capabilities declare required input types, one output and a verifier. A failed capability is excluded for the current run. Previously verified outputs remain available. The demo uses pure in-process Python functions and immutable synthetic inputs.

Limitations: no LLMs, persistence, sandbox, concurrency, permission enforcement, arbitrary plugin loading, durable transactions or learning. Search can grow exponentially with registry size. Input schemas are represented by string labels only; the read-only mapping does not deep-freeze arbitrary values. The experiment is not suitable for untrusted code or external side effects.

## Integration strategy

Investigate official provider SDKs for OpenAI, Anthropic, Gemini and local inference; Agent Skills for portable instructions; MCP for tools/resources; ACP and A2A for compatible external agents. Media and domain applications should use typed adapters rather than hard-coded branches in the kernel. Do not claim universal compatibility: adapters require explicit authentication, permission, capability and version tests.

## Initial design decisions

Python for the core, standard library for the first experiment, SQLite/event log for the planned persistence phase, optional TypeScript frontend later. Begin with deterministic capability search; add model-generated plans only as a constrained candidate generator, not as authority over safety or acceptance.
