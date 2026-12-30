# Software and systems engineering

[中文](../zh/engineering.md) · [Modules and interfaces](../book/methods.md#t5) · [Performance](../book/methods.md#t7) · [Full prompt](../book/prompts.md#p11)

Use the system in its working environment. Watch the most common task, a difficult case that exposes a limit and a step experienced users quietly work around. Decide who should gain a capability and which existing behavior must survive.

## Design

### High cohesion, low coupling and deep modules

Keep logic that changes for the same reason together. **One rule change should require one edit.** Put decisions where the facts are available. Make ownership of mutable state, dependency direction and interface semantics clear. A small interface should do substantial work for its callers.

Suppose three clients must determine whether a job completed, locate its last readable result and choose a resume offset. Even if each implementation takes a few lines, responsibility for recovery has scattered. Let the module that knows the state handle recovery. Give callers enough information to choose whether to wait, continue or start over.

For a new system, design the core operations and how they compose. For an existing one, read the implementation, callers and examples of intended behavior. Fix a local defect locally. When several callers keep patching the same defect, redesign the shared abstraction and update affected callers together. Give existing users a way to migrate when behavior they depend on changes.

### Representation, algorithms and implementation

Understand the structure, size and update pattern of the input. Mathematically equivalent representations can have very different numerical accuracy, memory requirements and parallelism. Write down the most expensive operation. How much of it does the problem itself require?

Choose data structures, languages, tools and hardware for the workload. Represent units, precision, missing values and uncertainty explicitly. Express intent in names and types. Use comments for mathematical reasons, external constraints and design tradeoffs the code cannot convey. Preserve licenses and public documentation. Remove stale explanations.

## Performance

**Amdahl’s law.** Hold the workload fixed. Set the time of the proposed optimization target to zero to bound the overall gain. Then set every other cost to zero. Can this step alone fit the budget? [Worked example](../book/judgment.md#work-backward-from-a-limit)

**Roofline model.** Estimate operations per byte moved. When bandwidth limits performance, try changing layout, blocking and reuse. When compute dominates, look for operations that sparsity, invariants, incremental updates or a different algorithm can eliminate.

**Tail latency and backpressure.** Mix short and long jobs. Watch which queues grow and which requests hold up the batch. Separate waiting, computation, synchronization and transfer. Compare elapsed time, throughput, resources, accuracy and failures under real workloads. Look beyond averages to rare losses and unexpected wins.

## Failure and recovery

Find the first divergence between expected and actual behavior. Reduce the case while preserving the original failure. Inspect the input, values passed between components and state actually written. Fix the cause where the system has enough information to do so.

**A timeout means the reply did not arrive in time.** Check whether a write or external action took effect. Where retries make sense, identify repeat requests, pace retries and return permanent errors promptly. Propagate cancellation to the work and release its resources. For tasks designed to outlive a session, specify who takes over, when to resume and where to retrieve the result.

During a live failure, protect work in progress and restore essential service. Follow through on the underlying cause. Never swallow a failure, manufacture success, hardcode an example or scatter workarounds among callers.

## Collaboration and delivery

Share goals, interfaces and constraints across parallel work. Preserve others' changes. Bring components together early on a real task to expose mismatched meanings, units, timing and resource assumptions.

Start in the recipient's environment. Complete the task's critical path. Exercise the difficult cases affected by the change and check that the results came from the intended run. Use comparable conditions and report regressions and extra costs. Leave essential startup instructions, dependencies and design decisions where a successor can find them. Organize files, code and data for maintenance and migration.
