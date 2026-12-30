# Agent systems: prompts, skills, tools, and loops

## What changes a model's behaviour

A model's output is set by its weights and its context. A prompt, a skill, a tool description, and a message inserted by a hook are all context. Context helps only when it supplies what the model lacks and cannot work out:

- the situation and the reader;
- the goal, and how to tell that it has been reached;
- local facts: how this repository builds, where the data lives, which conventions apply;
- real access: private data, a running environment, an instrument.

Telling a model what it already knows adds nothing and competes for attention with what matters. Agents fail mostly in judgment: what matters, when the work is done, when to change route. A stated goal and end condition often repairs that. More tools and more steps do not.

## Where a piece of guidance lives

Five places, which differ in when the guidance is present:

- The system prompt, present for every task: what holds for every task. Keep it short.
- A skill or a reference, present once the agent opens it: how to do one kind of work.
- The point of action (the instruction just before writing, the description of a tool field), present at one decision: the reader and the question in hand.
- A tool's output, present with the result: what the agent needs to interpret what it just did.
- Code (a hook, a type, a default, a permission), which acts every time, read or not: anything that must hold every time.

Place each piece where it is used, and state it in one place. A skill that depends on the model remembering to read it is often not read. Count how often it is.

The mechanism settles when guidance is present. How strongly it then acts varies with the model, the position in the context, the role the text arrives in, its format and length, and the kind of task. Treat these as variables, and find the placement for a given model and task by comparison.

## Writing a prompt or a skill

- Describe the situation, and give the reason behind each instruction.
- Say what to do, then say what is ruled out. Define a ruled-out class by what the sentence or action is doing, and give several different examples marked as illustrations.
- Use strong wording for the few choices that matter. Pair a prohibition with the useful action that replaces it.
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
- What the tool measured, what entered the context, and what changed the action are three different things. When behaviour is wrong, find which of the three failed.

## Loops and long-running agents

- Every round begins from a record that a reader with nothing else can continue from: the goal, what is established, what failed, the next step.
- State the end condition. The agent stops when it is met.
- One conclusion reaches the person once, when something changed or a decision is needed.
- Work given to a sub-agent follows `other-agents.md`. A system of several agents follows `teams.md`.
- When independent judgment is needed, have the harness collect each initial answer before revealing the others. Share task facts throughout; release interpretations after this step. Keep the separate answers and the joined result so that the contribution of exchange can be compared.
- Waiting and failure follow the five conditions in `engineering.md`.

## Making the system better

Observe real sessions: read what the agents wrote and did, and count what can be counted. Find the layer the fault comes from; many symptoms in one module often start in a shared layer beneath it. Make a change that addresses the cause, and compare with and without it on the same tasks. `improve.md` gives the full practice: how a change is judged, how experience becomes lasting capability, and how a system improves itself.

## Do not

- Add a component, a rule, or a step without comparing results with and without it.
- Stack rules to treat symptoms.
- Rely on a list of banned words in place of a description of what to do.
- Count more structure, more steps, or more confirmations as improvement.
- Let an agent's own plan or intermediate result be written into the person's goal.
- Claim a prompt improves performance before comparing it on real sessions. The paired tasks in [evaluation](../evaluation/README.md) can reveal specific behavior to investigate.
