# Agent systems: prompts, skills, tools, loops, and making a system better

## What changes a model's behaviour

A model's output is set by its weights and its context. A prompt, a skill, a tool description, and a message inserted by a hook are all context. Context helps only when it supplies what the model lacks and cannot work out:

- the situation and the reader;
- the goal, and how to tell that it has been reached;
- local facts: how this repository builds, where the data lives, which conventions apply;
- real access: private data, a running environment, an instrument.

Telling a model what it already knows adds nothing and competes for attention with what matters. Agents fail mostly in judgment: what matters, when the work is done, when to change route. A stated goal and end condition often repairs that. More tools and more steps do not.

## Where a piece of guidance lives

- Always present, in the system prompt: what holds for every task. Keep it short.
- Read before the work, in a skill: how to do one kind of work.
- At the point of action, in the instruction just before writing or the description of a tool field: the reader and the question in hand. This position has the strongest effect.
- With the result, in a tool's output: what the agent needs to interpret what it just did.
- In code, as a hook, a type, or a permission: anything that must hold every time.

Place each piece where it is used. A skill that depends on the model remembering to read it is often not read. Count how often it is.

## Writing a prompt or a skill

- Describe the situation, and give the reason behind each instruction.
- Say what to do, then say what is ruled out. Define a ruled-out class by what the sentence or action is doing, and give several different examples marked as illustrations.
- Write calmly. Emphasis on everything is applied to everything.
- Protect reasoning from "be concise", and narrative from the standard of exposition.
- Use one language in examples. Say each thing once.
- A person's goal and the task given to a worker are separate fields. The goal holds the need. The task holds the method and the expected outputs. What an agent adds on its own initiative never enters the goal.
- A rule drawn from one case is a guess about a class. Find what the case is an instance of before writing the rule.

## Tools and their results

- Few tools, each with one clear purpose. Where a shell exists, a short script often serves better than a wrapper.
- A result states what was done and what was observed, with units and the action it belongs to.
- A failure states what was attempted, what failed, and what is still valid, so that the caller can continue.
- When output is cut short, the result says so and says how to read the rest.
- A procedure written for a weaker model's fault burdens a stronger one. Remove it when the fault is gone.

## Context and memory

- An agent should respond the same to differences of wording that change nothing, and differently to information that changes the goal, the support for a claim, or the available actions. Both can be measured.
- Every item carried forward keeps its status: established, inferred, or guessed. Summaries drop this first.
- What sits nearest the point of action counts most.
- What the tool measured, what entered the context, and what changed the action are three different things. When behaviour is wrong, find which of the three failed.

## Loops and long-running agents

- Every round begins from a record that a reader with nothing else can continue from: the goal, what is established, what failed, the next step.
- State the end condition. The agent stops when it is met.
- One conclusion reaches the person once, when something changed or a decision is needed.
- A sub-agent is given the goal, what done looks like, what is known, the constraints, and what to return. What it returns is material to judge.
- Waiting and failure follow the five conditions in `engineering.md`.

## Improving a system, including one that improves itself

1. Observe real sessions. Read what the agents wrote and did, and count what can be counted.
2. Find the layer the fault comes from. Many symptoms in one module often start in a shared layer beneath it.
3. Change one thing, the smallest that reaches the cause. Prefer removing or merging to adding.
4. Compare with and without the change on the same tasks with the same model, several runs each. Report the spread as well as the mean, and read the outputs.
5. Keep the change only if the task result improves, or the same result takes less time, compute, or attention, and nothing important got worse. Research ability comes first.
6. Record what was tried, what moved, what did not, and what was not measured.

The tasks and the measure are fixed before the change and are independent of it. A system that can edit its own evaluation, or is tuned on the tasks it is scored on, shows improvement that is not there. A component that helps one model may hurt another, so compare on the models that will run it.

## Do not

- Add a component, a rule, or a step without comparing results with and without it.
- Stack rules to treat symptoms.
- Rely on a list of banned words in place of a description of what to do.
- Count more structure, more steps, or more confirmations as improvement.
- Turn one user's remark or one failed run into a global rule.
- Let an agent's own plan or intermediate result be written into the person's goal.
- Change the prompts or runtime text of a working system without a comparison on real sessions.
