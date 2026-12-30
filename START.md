# Make AI Better · How to ask

[中文](START.zh-CN.md) · [More prompts for specific tasks](prompts/fieldwork.md)

Start with **what you want to accomplish** and one piece of material that shows the difficulty. If all you know is where something feels wrong, start there.

```text
I want [person] to be able to [do something]. Here is [the original or an example]. I'm stuck at [specific point]. Start there.
```

For the same problem, a single sentence can change who takes the most important step.

- **I need the answer.** “Give me the full solution. Which assumptions justify the decisive step?”
- **I want to learn.** “Let me finish my attempt. Find the first choice I got wrong, give me a hint and wait for me to try again.”
- **I want a second approach.** “Work it out independently before reading my draft. Find where our approaches first diverge and use the original problem to settle the difference.”

## Details that change the work

Use whichever lines matter for this task.

| What you know | How you might say it |
|---|---|
| The use | Tomorrow we decide whether to renew the lease. Pull out the clauses that affect that choice. |
| The source | Here are the original records and the last summary. Check discrepancies against the records. |
| The gain worth pursuing | We can run this once overnight. If it finished during a meeting, we could compare designs on the spot. |
| What can change | The delivery date is fixed. You can rearrange operations and build missing tools. |
| A choice you admire | I like how this opening lets readers encounter the problem before naming it three paragraphs in. Try that with my material. |
| Your hunch | I suspect price. Find an observation that would distinguish price from waiting time. |
| Who decides | Revise the draft independently. Leave prices and promises to clients for me to decide. |
| What success looks like | Watch someone who had no part in the design try the first operation using this page alone. See where they pause. |

## Four starting points

**Get something done**

```text
By [time], I need to use [material] to accomplish [goal]. Keep [requirement] intact. Choose the approach and deliver [usable result]. Ask me only for information I alone can supply that would change the outcome.
```

**Advance a research question**

```text
We want to understand [question]. The strongest existing result [source or data] leaves [observation] unexplained. My conjecture is [idea]. Decide independently which premise most deserves a challenge. Complete a derivation, construction or experiment that can settle whether we should pursue this route or change course.
```

**Build or improve a system**

```text
People use [current method] to do [task]. Reaching [target] would let them [new use] for the first time. Preserve [capability]. You may redesign [parts]. Take [hard case] from the normal starting point to a usable result. Return a working implementation and its measured costs.
```

**Write or design**

```text
I want [audience] to realize or feel [change] at [moment]. Here are my materials and a work I admire. Identify the choice that creates that effect in the original, then make [piece] from my own material. Keep [detail I care about].
```

## Two choices that change the brief

### Which wait should be a hundred times shorter?

Suppose an art conservator waits 200 seconds to see the whole image after each adjustment. To work interactively, she needs a preview within two seconds. Decoding the original alone takes 18 seconds. Even if every later step were instantaneous, decoding from scratch each time would put the target out of reach.

```text
I adjust colors repeatedly on a single image. The first load can take time. After that, each change must reach the full preview within two seconds. Here are the image, a session recording and the current implementation. You can cache intermediate results. Keep the output resolution. Find what remains valid after an adjustment, then change the implementation. Measure first load, repeated changes and switching images separately. Include extra memory use.
```

If the conservator browses thousands of images once each, the first load becomes the main cost. **The value of the design depends on which wait matters.**

### A question borrowed from fiction

In O. Henry’s [*The Gift of the Magi*](https://www.gutenberg.org/files/7256/7256-h/7256-h.htm), each person sells something precious to buy the other a gift. Each sale puts the other’s gift temporarily out of use. Carry that relationship into a new setting.

> The book club meets on Saturday. Knowing Jo can only come on Sunday, the host moves the meeting for her. Jo has just traded shifts to get Saturday off.

**For a play**, preserve the moment when the two discover what each did for the other.

```text
Write a two-minute scene. Let the audience see what the shift swap cost Jo before she gets the message about the new date. End on a choice she makes. Leave her feelings unspoken.
```

**For the organizer**, find what each person assumes about the other while there is still time to act.

```text
Here are the old schedule and the latest messages. Find who has already rearranged their plans around the original date and which changes can still be undone. Draft a message to check availability before committing to a new date. Keep both people's options open.
```

The question travels well beyond the story. **Whose decision made an option someone else was counting on less valuable?**

[Download the repository](https://github.com/Eidolve/Make-AI-Better/archive/refs/heads/main.zip), unzip it and open [web/index.html](web/index.html) in a browser to combine prompts for your task.
