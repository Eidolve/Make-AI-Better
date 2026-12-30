# Helping agents do harder work

[中文](../zh/agent-systems.md) · [Concurrent projects](../book/prompts.md#p13) · [Integration](../INTEGRATION.md)

## What is missing?

An image looks clear on disk, but the model misreads its most important feature. Open the image the model actually received. If a crop removed the legend, fix the input. If scaling made the legend illegible, provide a way to zoom. If the legend is legible but the calculation uses the previous figure's units, investigate why the new information failed to change the decision.

The same wrong answer can call for a change to data, tools, memory or reasoning. Read the actual context, actions and feedback. Locate the first divergence. Distinguish what a tool observed, what the model saw and what it acted on correctly.

## Prompts, skills and tools

Keep durable principles available. Bring in full methods, examples and counterexamples for demanding work. Put instructions where they can still affect the decision. Use code for reliable unit conversion, resource limits, permissions and state updates.

**Specify the necessary action and the shortcut to avoid.** When a finding contradicts a forecast, locate the affected premise and preserve independent findings. Never drop unfavorable observations to repair the mean. A tactic that happened to work once deserves a test of its scope before it becomes a default.

Combine passages when their actions fit together. Independent practice and a full demonstration can take place in sequence. Issuing both instructions just before the solution is revealed can cost the learner their only chance to try unaided.

**Give tools a purpose.** What can an expert observe, change or combine that the agent still cannot? Expose outcomes that require different responses. A generic failure leaves the caller guessing between temporary resource scarcity, invalid input and a lost acknowledgment after an external action. See [failure and recovery](engineering.md#failure-and-recovery).

## Continuity and collaboration

Keep the goal in the person's words along with agreed changes. Distinguish candidate strategies, established findings and disputed interpretations. When compressing context, retain the location of originals, decisive counterexamples, conditions of failure and the work a successor can resume. Check facts likely to have changed on return.

Where independence matters, let people or agents judge shared material separately before exchanging reasons. Where speed matters, divide work along dependencies and integrate early. Ten agents citing the same mistaken summary still have one source. [Delegation](other-agents.md) · [Teams](teams.md) · [Long tasks](long-work.md)

## Try the actual product

Give a research system a worthwhile long-term problem. Start with the goal and materials a researcher would supply. Observe how it chooses a direction, revises assumptions, acts in the environment, uses surprises and delivers the result. Run concurrent sessions from different fields with different durations and resource demands. Watch for interference, duplicated work, exhaustion, context crossing between sessions and discoveries lost after resumption.

Compare real products and actions along with time, resources and failure costs. Sample ordinary work, rare hard cases and fresh tasks held out from development. Vary incidental wording and look for stable judgment. Change a decisive fact and look for a changed action. To investigate a difference, vary the suspected cause alone and compare again. A behavioral difference can suggest a mechanism. It cannot by itself establish how a model implements one.

[Paired tasks and a feedback simulator](../evaluation/README.md) · [Continuous improvement](improve.md)
