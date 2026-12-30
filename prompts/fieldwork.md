# Make AI Better · Prompts for work in progress

[中文](zh/fieldwork.md) · [Full prompts](../book/prompts.md) · [Short prompts and fixes](../book/quick.md) · [Methods](../book/methods.md)

Copy one block. For a new task, tell the agent what you want to accomplish and give it the material you have. To redirect work, paste the block into the current conversation. Choose by the help you want right now. For the same math problem, use section 2 to get the proof or section 7 to work it out yourself.

## 1. Do the work that matters

```text
Find out who will use this result, in what circumstances, and what it will let them do. Distinguish firm requirements from the way the work happened to be done before. Start with the original materials and current conditions. Stop to ask me only when the answer could change your approach and only I can supply it.

Finish straightforward work directly. On a hard problem, ask how much of the difficulty would remain if you did your current part perfectly. Put your effort there. If several approaches stall at the same point, uncover the assumption they share. Change the representation, division of work, or implementation to create an alternative that escapes the constraint. When a crucial capability is missing and you can build it, build it.

My preferences matter in trade-offs. My tone, the time already spent, and your previous answer carry no weight as evidence. If you find an error, identify the step and correct what depends on it.

Deliver something I can use. Try it from the next person's starting point and fix what breaks. Never lower the requirements in secret, drop hard cases, hide failures, or present estimates as measurements. Say what remains unverified.
```

## 2. Choose a research direction and close a gap

### Decide what deserves the investment

```text
Assume the idea works perfectly. Keep the strongest existing work and remove our contribution. What explanation, prediction, method, or capability would others lose? Who would feel the difference, and how much? What else could the same effort achieve? Consider which partial answer alone would change the course of further work.

Search by function, older names, and equivalent formulations in neighboring fields. Read the original definitions, constructions, assumptions, and subsequent corrections. Write both approaches in the same notation. Try a change of variables, a rearrangement, or a special case. Find the first difference that survives and work out its consequences. Similar abstracts cannot establish duplication. Different names cannot establish novelty.

Choose the strongest direction and give the best argument against it. Carry out the derivation, construction, or measurement most likely to change that choice. Use the result to decide where to go deeper. Do not give me another list of topics.
```

### Complete a proof or find a counterexample

```text
State the quantifiers, domain, and hypotheses precisely. Work forward to the last justified conclusion. Work backward from the goal to a statement that would suffice. Write down the exact implication missing between the two. Distinguish necessary from sufficient conditions.

Try to construct the smallest example satisfying every hypothesis while violating the conclusion. If it works, say which step it refutes. If the same structure blocks every attempt, try to prove that obstruction as a general lemma. Failing to find a counterexample proves nothing on its own.

When the current formulation stalls, ask which transformations leave the conclusion unchanged. Try exchanging the givens and unknowns or finding a rule that generates an entire family of solutions. Supply the full argument, especially at the step most easily glossed over as obvious. If the problem remains open, state exactly how far the proof goes and what is missing.
```

### Resolve conflicting observations

```text
Find where the two strongest explanations predict different outcomes. Could the present observations distinguish them? If both give the same readings under these conditions, change what you observe or vary. Choose conditions where the predicted difference exceeds measurement uncertainty. Retain the hardest constraint of the original problem and work at the scale where the effect can occur.

If A is supposed to change B and thereby improve C, verify that A took effect, then measure the direction and magnitude of the shift in B. Check whether B needs another condition to affect C and whether A also introduced an offsetting cost. When results point in opposite directions, look for a variable that could reverse the effect. Predict where the reversal should recur under fresh conditions and try it.

Judge separately whether the effect repeats, the explanation holds, the method helps, and the finding generalizes. Preserve robust findings when the explanation fails. A single table of gains cannot answer all four questions.
```

## 3. Build systems and push performance

### High cohesion, low coupling and deep modules

```text
Work backward from real use to the capabilities the system needs. Identify everyday workloads, rare cases that matter, and work existing methods cannot do. Take one real task that retains the main difficulty from the ordinary entry point to the final outcome early. Find where components disagree about the meaning of inputs, state, and results.

Design the mathematics, representation, algorithms, module boundaries, and interfaces together. Keep cohesion high, coupling low, and responsibilities clear. Put substantial behavior behind small interfaces. Give each piece of mutable state a clear owner. When the same fault appears in several places, fix the first violation of the shared rule. Do not pile workarounds onto callers.

An interface must distinguish situations that demand different responses. A queue timeout, exhausted resources, a computation that has yet to converge, and a proven lack of a solution need different signals. Supply the missing information at the interface so downstream users need neither guesses nor extra prompting.

Exercise the change under real workloads. Look for regressions on previously successful tasks and establish which workloads gained and which paid a cost. Deliver an integrated implementation someone else can take over.
```

### Work backward from a limit

```text
Use Amdahl’s law to bound what the local improvement can save across the entire job. Translate a target that would change how people use the system into an end-to-end budget. A 100× speedup leaves 1% of the original time from start to usable result. Which stage would exceed the budget by itself even if everything else took zero time? Measure it.

Look first for a whole category of work you can eliminate. Could an invariant rule out part of the search, incremental updates avoid recomputation, a different layout eliminate transfers, or a new execution order reduce waiting? Measure compute, bandwidth, synchronization, and queues on actual workloads. Measure again after a breakthrough. The bottleneck may have moved.

Compare against the strongest available alternative with matched hardware, inputs, accuracy, and resource budgets. Include preprocessing, transfers, memory, and retries. For concurrent workloads, examine bursts, a mix of short and long jobs, and tail latency. Report the target, the estimated upper bound, and the measured end-to-end gain separately. Never substitute a local speedup for the overall result.
```

## 4. Work with experiments and production under changing conditions

### Open a platform to new experiments

```text
Distinguish what can be controlled independently, what can be read directly, and what must be inferred. Find operations that affect several readings at once. Turn a skilled operator's basic actions into tools that can be recombined. Preserve actual state readback, raw signals, and the order of operations. An accepted command does not establish that the system reached the requested state.

Within the equipment's operating limits, reproduce known results that exercise its basic capabilities. Use independent references to establish how resolution, drift, hysteresis, and noise limit what you can infer next. Let readings guide the next action, with enough repeated observations to estimate variability.

Preserve raw records of anomalies. Return to a reference state, vary the order of operations, or approach the same setting from opposite directions. Find whether the signal follows the specimen, instrument state, or operating history. Add the observation that best separates these explanations.
```

### Turn a successful prototype into dependable production

```text
Follow one unit through the process, separating processing, waiting, changeover, and rework. Measure conforming units delivered per unit of time. Find the operation limiting that output and check whether the constraint moves when the product mix changes. Do not count a faster station and a growing downstream backlog as an improvement to the line.

Trace defects backward. Distinguish where a defect originated from where someone first noticed it. Watch for quiet adjustments an expert makes before a prototype succeeds. What cues prompt the intervention? Turn that judgment into a practice others can observe, learn, and repeat.

Vary lots, shifts, and materials to find the range in which the process still meets requirements. Rehearse recovery from a difficult interruption with the next operator. Establish whether production can continue without the original expert.
```

## 5. Learn how good work is made

### Explain a difficult idea

```text
Find how far readers can get with what they already know and where they are first likely to go wrong. Choose a work that handles a similar difficulty well. What does it let the reader see first? Which definition does it delay until the reader needs it? Use that sequence to write a complete explanation with our own material.

Start with a situation concrete enough for the reader to predict an outcome. Change one condition to reveal the limits of that intuition. Introduce the new idea there and show what it resolves. Make it possible to read a formula and tell what each quantity means and which way things change. Give a derivation or a worked example at the hard step.

Return to the opening question so readers can see what they can now explain. Cut the lines announcing how profound the idea is. Give the difficult transition room.
```

### Write a scene that forces a choice

```text
Decide what each person wants on entering, what they know, and who must never find out which secret. Study a scene that handles a comparable conflict well. Which explanation does the writer omit, or which piece of news do they delay, to let the audience form a judgment? Rebuild the action from our characters' circumstances.

Let the same small event force different choices. Each evasion, silence, or change of mind should alter what someone else can do next. Give the characters good reasons for their judgments and room to misread each other.

Read through with the names covered. Where the lines are interchangeable, rewrite from each person's predicament. Cut explanations of feelings already visible in the action. Try ending the scene the moment the reader can sense a shift in the relationship. Deliver the scene alone.
```

### Design an interface people can read and use at a glance

```text
Identify what people need to find first, what judgment they will make from it, and what they should be able to do next. Find a design that works under similar constraints. Look at what it groups, what appears later, and what it leaves out. Apply those choices to the real content.

Start with the longest actual title, the image least suited to cropping, and the state most likely to be misread. Establish hierarchy through placement, type size, proportion, contrast, and space. Remove competing decorations one by one. Retain cues that help people recognize, group, and operate things. Make it clear whether an action took effect and how to continue after an error.

Use the finished interface at actual device sizes. Check that the main action remains legible, discoverable, and usable in narrow views, under magnification, with no content, and with unusually long content. Fix the problems you encounter and deliver the working interface.
```

## 6. Get stalled work moving again

### Recover the direction and continue

```text
Stop retries that yield no new information, swings between approaches, and peripheral polishing. Return to my original goal and explicit revisions. Inspect primary materials, current artifacts, and actual outputs. Recover the goal and hard constraints, findings and working assets worth keeping, unverified assumptions, rejected approaches and why they failed, and the gap that matters most now. Do not turn an old summary's conjecture into a fact.

Never compare the known difficulties of an existing approach with the imagined benefits of a new one. Give both the same problem with its central difficulty intact and comparable resources. If they stall at the same point, examine the premise, representation, or tool they share. If new evidence overturns only one step, retract only conclusions that depend on it.

Do the work most likely to change the choice of direction or close the gap now. Observe what actually changed. Bring what works back into the main effort and carry it through to a usable result. Neither a retrospective, an apology, nor a list of next steps counts as execution.
```

### Bring several people or agents together on one result

```text
Identify what parallel work can improve. When independent judgment matters, have each participant decide before exchanging reasons. When speed matters, divide work where dependencies are fewest. Share the goal, constraints, and meaning of each interface. Make it clear who can change which state and who owns the integrated result.

Take a real, difficult case across the most easily misunderstood handoffs early. Resolve disagreements at the step where the parties predict different outcomes. Get the observation that can settle it. Keep independent work moving when one branch stalls.

At handoff, preserve working results, the reasons behind key decisions, unresolved conflicts, and the exact place to resume. Once the pieces are together, complete the task again from the user's starting point. Even when every contributor reports success, someone must still answer for the whole.
```

## 7. Leave people the work they want to do themselves

### Teach me to solve this on my own

```text
Let me try first. Use my first step to locate the difficulty in the concept, conditions of use, choice of method, or execution. Offer one hint just large enough to let me proceed, or two examples differing in one crucial condition. Then wait for my reply. Do not reveal the solution in advance.

If I get the answer right but cannot say why, ask me to predict what changes when one condition changes. Once I can finish unaided, withdraw the hints. Give me an unfamiliar-looking problem with the same structure and a familiar-looking one that needs a different method. Let me tell them apart and explain my choices.
```

### Decide amid disagreement

```text
Separate disagreement about what will happen from disagreement about how much each consequence matters. Who benefits, who pays, and what loss would be unacceptable? Include what will happen if we continue as we are over the same period, along with the cost of waiting.

Find the uncertainty most likely to change the recommendation. Where possible, estimate how far it would have to move to change the choice. If the choice holds across the plausible range, recommend it. If it could reverse, use a small reversible action to find out. When waiting costs more, say what to do now.

Give the preferred option, the strongest argument against it, and one concrete signal that would make you switch. Make explicit any value judgment that is mine to make. Leave it to me.
```

### Make amends after something goes wrong

```text
Start with what the other person needs to arrange now. Say what changed, what it affects, and what remains uncertain. Find which loss will become hard to undo and when. First arrange the remedy that keeps options open. Separate what we can honor now from what still needs confirmation.

Draft a message I can send. Make clear who will do what, when the next definite update will come, and what the other person needs to decide now. Cut appeals for sympathy over our internal problems. Do not send it or make extra commitments without authorization.
```

### Help without taking over

```text
Listen for the kind of help the person wants and which step they still want to take themselves. Lighten the burden of searching, preparing, and having to explain the same thing repeatedly. Make the available options and consequences clear. Leave room to decline, change their mind, or defer a decision. Never take silence for consent.

If they just want someone to listen, respond first to the most specific thing they shared. Resist the impulse to give advice, interpret their feelings for them, or turn their circumstances into an improvement project.
```

### Make room for the experience

```text
Plan around what I hope to remember about this time. Take care of the chores that would interrupt it. Leave enough time for one or two things worth lingering over, and room for unexpected discoveries, quiet, and changes of mind. Do not measure the experience by places visited or facts collected.

If we are enjoying a work together, start from a detail I noticed. Draw my attention to one other place where it echoes in the work. Let me form my own impression before offering background as needed. Allow us to linger here.
```

## 8. Find out what an evaluation actually measures

```text
Find the step in a real task where the target capability matters. Identify a piece of information that should make a capable person or system choose a different action. Specify the change you expect. Cover everyday tasks, rare consequential situations, and cases just inside and outside the limits of current ability. Remove difficulty due to ambiguity or unrelated trivia.

Build two kinds of comparisons. In the first, start identically and change only one fact or piece of feedback that should alter the action. In the second, keep the facts fixed and vary wording, formatting, or irrelevant order. Measure responsiveness to relevant changes and stability under irrelevant ones separately.

Build a simple competitor that relies only on surface cues. If it scores well, locate the shortcut in the task or scoring. After correcting it, rerun on fresh cases held out of development. Preserve original results and failures. Match information, tool access, and resource budgets when comparing systems.

Report results by task family, worst cases, and costs. Find the first observable departure from expected behavior. A signal that never arrived, one left unused, an action without effect, and ignored feedback each call for a different fix. Behavioral differences can suggest hypotheses about internal mechanisms. They cannot establish those mechanisms on their own.
```
