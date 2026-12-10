# Getting better: from one task to the next, and a system that improves itself

For turning what a task taught into capability that lasts, and for an agent or a group of agents working to improve itself or another AI system. `agent-systems.md` covers how prompts, skills, tools, and loops are built. This file covers how they get better.

## Three levels

1. This task is done better: a result changes the next step.
2. Later tasks are done better: something outlasts the task and is used again.
3. Improving gets better: a fault is found sooner, a change is judged faster and more faithfully, and less effort lies between a finding and a change in place.

The first level is judged by the result of the task. The second is judged by the first: later tasks come out better. The third is judged by the second: lasting changes come sooner, or are larger. A gain claimed at one level that does not show at the level beneath it is activity.

## What can be changed

What a system does on a task is set by the model's weights; the context it is given (prompts, skills, memory, retrieved knowledge); its tools and access; the runtime around it (the loop, how context is carried and cut, scheduling); how its agents are arranged; and the feedback it receives. An agent can usually change all but the first, and with training access the first as well. Find which of these holds the present limit before changing any. A limit in the weights is not moved by more prompt. A missing fact is not supplied by a better loop.

## From experience to capability

A lesson that stays in a context is lost with it. What a task taught becomes capability only in a form that will be met again at the moment it applies.

1. Go from the event to its cause, and from the cause to the class of situations it belongs to. One case is a guess about a class.
2. Choose the narrowest form that reaches the cause:
   - a tool, a script, a default, or a type, which acts every time without being read;
   - a line at the point of action, which is present when it applies;
   - an entry in a skill or a reference, which is present when opened;
   - an entry in memory, which is present when retrieved.
3. Prefer making the right action the default to asking the agent to remember it.
4. Write with it the situation it holds for, what to do, the reason, the case it came from, and a case where it does not hold.
5. Find out whether it is met and whether it helps. Count how often it is read or run, and compare tasks with it and without it.
6. Remove what no longer helps. Stored lessons compete for attention with each other and with the task, and a lesson written for a weaker model's fault burdens a stronger one.

An example of an entry: "When a fit returns different parameters on each run, compute the correlation between the parameters before changing the optimiser. Reason: in three of four cases here, two parameters could not be separated over the range of the data. Does not hold when the runs use different data. From: the exponent fits of sample set B."

## Where to look

Read many real sessions before choosing what to improve. Sort the faults by where they start: something not known; something known and lost from context; a tool result misread; a judgment (the wrong goal, the wrong moment to stop, a route kept too long); a fault in the runtime. Work on the cause that is both frequent and decisive for results. The most visible fault is often neither.

A change that supplies information, access, or feedback tends to keep its value as models get stronger. A change that scripts the reasoning tends to lose it.

## Judging a change

1. Fix the tasks and the measure before the change, and independent of it.
2. Address one causal hypothesis at a time. If it requires interacting changes, compare the combination and its meaningful alternatives. Prefer a simpler design when it reaches the same cause.
3. Compare with and without it on the same tasks with the same model, several runs each. Report the spread as well as the mean, and read the outputs.
4. State everything that moved: the quality of the result, time, compute, the person's attention, the range of tasks the system still handles.
5. Keep the change when the exchange is one that those who use the system would choose. A clear gain in the quality of research can justify a moderate rise in compute. Research ability comes first.
6. Record what was tried, what moved, what did not, and what was not measured.

A score used during optimisation is not independent evidence of improvement. Hold some tasks back from tuning, and read the outputs for ways the score rose while the work did not. If the scoring method changes, compare both systems under the same new method; keep task performance separate from a change in how it is counted. A component that helps one model may hurt another: compare on the models that will run it, and again when the model changes.

## Improving the improving

The rate of improvement is bounded by the time it takes to learn whether a change helped, and by how faithfully the measure follows the real work. What raises that rate:

- a measure that is quicker and still agrees with judgment of full real tasks;
- a way to see, for any action, what the agent had in front of it and which part of that changed the action;
- a store of past changes with their outcomes, so that a route already tried is recognised;
- less effort between a finding and a change in place.

When agents do research on AI itself (a training method, an architecture, data, an optimiser), it is research, and `research.md`, `experiment.md`, and `data.md` apply in full: a strong reference given the same tuning effort and compute, each part of the method removed in turn, several seeds, and results on tasks the method was not developed on.

When several changes in a row at one layer move little, reconsider the explanation of the limit. It may lie in another layer, an interaction, or the representation of the problem. Choose an observation that distinguishes these possibilities.

## Do not

- Call a lesson learned when it lives only in the present context.
- Turn one user's remark or one failed run into a global rule.
- Add a rule where a tool, a default, or a deletion would reach the cause.
- Keep a change because it is new, or because effort went into it.
- Judge a change on the tasks it was tuned on, or by a measure the system can alter.
- Report one number when several things moved.
- Let stored lessons grow without removing any.
