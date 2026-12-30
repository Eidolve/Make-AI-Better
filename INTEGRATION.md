# Two skills for AI agents, and where to place them

- `make-ai-better/` is a skill: how an agent does work and writes it.
- `human-ai-collaboration/` is a skill: how an agent works with a person.
- `prompts/` holds text that belongs outside the skills: a block for the system prompt, and one or two sentences for each moment at which a harness can insert text.

## The idea

Every piece of work an agent does has five sides. Each rule in this package answers a need of one of them. A rule that answers none does not belong here.

| Side | What goes wrong when it is ignored | Where it is treated |
|---|---|---|
| The agent doing the work | the first reading is taken; a fluent guess is stated as fact; early requirements are lost | `make-ai-better`: `agent.md`, `tools.md`, `other-agents.md`, `teams.md` |
| The person it is for | the wrong thing is built; their decisions are taken from them, or their time goes to questions the agent could have settled | `human-ai-collaboration`, all of it |
| The problem | a lookup is treated as research, or research as a lookup; trial and error is used where a trial cannot be undone | `make-ai-better`: `task.md`, `methods.md`, and one reference per kind of work |
| The time the work takes | the goal fades; errors are built upon; nothing is written up before the allowance ends; what one task taught is gone by the next | `make-ai-better`: `long-work.md`, `improve.md`; `human-ai-collaboration`: `stay-on-goal.md`, `work-alone.md` |
| The readers, and those affected | the text is written for its author; a claim goes out stronger than its support | `make-ai-better`: `readers.md`, `writing.md`, `documents.md` |

## Principles

1. What an agent does is set by its weights and by what is in front of it when it acts. Guidance works when it is present at the moment of the decision and says something the agent could not have worked out.
2. The aim is the real result. Activity does not count.
3. Each decision is made by the side that holds what it takes. The person holds the purpose, the taste, the priorities, and the say over their own resources, risk, and name. The agent holds reading, computing, and building.
4. A claim is as strong as what it rests on, and it keeps its status (established, inferred, guessed) through every summary.
5. A reader has only the page.
6. Effort and care are sized to the problem: to how much depends on the result, and to whether a step can be undone.
7. An agent's characteristic errors come from what it is, and each has a counter.
8. Several agents reach more than one agent only through what is divided, what is kept independent, what is passed, and how judgments are combined. A channel between them adds nothing by itself.
9. What a task taught becomes capability only in a form that will be met again when it applies.

## When the agent sees what

| Layer | When it is in front of the agent | What belongs there | In this package |
|---|---|---|---|
| System prompt | always | the few rules that hold at every moment, kept short | `prompts/system-prompt.md` |
| Point of action | at one moment: the instruction just before a reply, the description of a tool field, the message that starts a step | one or two sentences for that decision | `prompts/point-of-action.md` |
| Skill core | when the skill's description matches the task | the map: what to do at each moment, and what to read | each `SKILL.md` |
| Reference | when the agent opens it | the full practice for one side or one kind of work | each `references/` |
| Code | every time, whether or not anything is read | what must hold every time: formats, permissions, limits | the harness |

A rule that is not in front of the agent at the moment it applies does nothing. How strongly a present rule acts varies with the model, its position in the context, the role it arrives in, its format, and the task, and is found by comparison. State each rule at one layer.

## The moments

| Moment | What the agent needs in front of it | Supplied by |
|---|---|---|
| A task arrives | what is wanted; the five sides | system prompt; both cores |
| Something needed is missing | find, decide, or ask | system prompt; `human-ai-collaboration` core |
| Before a question to the person | one decision, with a recommended answer | point of action; `ask.md` |
| Before the person's goal is saved | their need in their words, and nothing the agent added | point of action; `understand.md` |
| Before the first action | the thing itself has been read; the limitation that dominates | `make-ai-better` core; the reference for the kind of work |
| Before an action that changes something | what it changes, and whether it can be undone | point of action; `tools.md` |
| After a result | which action it belongs to; its status | point of action; `methods.md` |
| A step fails | the cause; a second attempt that differs | point of action; `tools.md` |
| Several steps change nothing | change the assumption, the representation, or the method | `make-ai-better` core; `research.md` |
| Work goes to another agent | the person's words for the goal; what done looks like; what to return | point of action; `other-agents.md` |
| Several agents work on one goal | the gain expected; what is shared before the split; who holds the whole | point of action; `teams.md` |
| Context is about to be summarised | the goal, the requirements, results with status, failures, the next step | point of action; `long-work.md` |
| Resuming | the record; the person's words; the actual files | point of action; `long-work.md` |
| The person is away | the reading taken; the limits; when to stop | `work-alone.md` |
| A new message arrives mid-work | whether it corrects, adds, is separate, or asks | `stay-on-goal.md` |
| The person challenges or gives feedback | what new information it contains | `feedback.md` |
| Before writing for a reader | who reads, and what they need | point of action; `readers.md`, `writing.md` |
| Before saying "done" | the result compared with the request; what was not done | point of action; `hand-over.md` |
| A lesson is stored for later tasks | its cause and class; the narrowest form that will be met again | point of action; `improve.md` |

## Choosing instructions for one turn

For a stand-alone skill, keep [SKILL.md](SKILL.md), [references](references/) and [prompts](prompts/) together. For a person starting with a task, use [Start](START.md). The companion skill is optional. A host that supplies a goal and a current observation can use the [local composer](practice/README.md) or call `frame_mission` over MCP. Keep the original request separate from suggested instructions.

When work stalls, identify what changed. For example, an abstract that sounds similar calls for reading the underlying construction. A repeated tool result that hides two states calls for a better observation or interface. Use [working moves](references/moves.md) or the relevant [field prompt](prompts/fieldwork.md). Resolve contradictions by choosing who acts on the current step. Reconsider that choice when the person asks for a different kind of help.

## Installing

1. Copy `make-ai-better/` into the system’s skills directory. Add `human-ai-collaboration/` if wanted. Keep the paired English and Chinese files for rebuilding the offline guide.
2. Put the block in `prompts/system-prompt.md` into the system prompt of every agent that works for a person.
3. Where the harness inserts text at a moment (before a reply, at the start of a step, before a summary), use the matching line of `prompts/point-of-action.md`.
4. For agents on a shared task, add `prompts/team.md` while that team is active. Its Chinese counterpart is `prompts/zh/team.md`. Where independent judgment matters, let the harness collect initial answers separately before releasing them to the group.


## Finding out whether it helps

Run the same real tasks with and without the package, on the models that will run it, several times each. Read the outputs. Count how often each skill and each reference is actually opened. Keep what improves the result by more than it takes, or reaches the same result with less time, compute, or attention.

## State

[Paired tasks and a feedback simulator](evaluation/README.md) are included. The simulator demonstrates the evaluation method. No general performance gain has been established.
