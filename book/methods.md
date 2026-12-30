# Make AI Better · 30 questions, 180 methods

[中文](methods.zh-CN.md) · [Home](../README.md) · [Full prompts](prompts.md) · [Short prompts and fixes](quick.md) · [Exercises](pairs.md)

Each chapter opens with a question and a prompt. The examples show when to use each method. Method numbers match the original handbook.

<a id="contents"></a>

| Chapter | Starting question | Methods |
|---|---|---|
| [01 Choosing a problem](#t1) | Which problem deserves the next week? | 1–6 |
| [02 Principles and constructions](#t2) | Would a different representation move the hard part? | 7–12 |
| [03 Experiments and inference](#t3) | Which observation would separate the explanations? | 13–18 |
| [04 Models and evaluation](#t4) | The score rose. What can the model now do? | 19–24 |
| [05 Modules and interfaces](#t5) | If one rule changes, how many places must change? | 25–30 |
| [06 Failures and recovery](#t6) | Where did the failure begin, and what would prevent a repeat? | 31–36 |
| [07 Performance and concurrency](#t7) | If one step were free, how much faster could the whole job get? | 37–42 |
| [08 Product and interaction](#t8) | What does someone need to see and do next? | 43–48 |
| [09 Research in progress](#t9) | Does a promising result justify staying the course? | 49–54 |
| [10 Long-running development](#t10) | How can each handoff make the next change easier? | 55–60 |
| [11 Starting with one sentence](#t11) | What if I cannot yet frame the question? | 61–66 |
| [12 Tracing a claim](#t12) | Ten articles agree. How many independent observations are there? | 67–72 |
| [13 Comparisons and decisions](#t13) | Which change would reverse the recommendation? | 73–78 |
| [14 Invention and discovery](#t14) | How do we find approaches that work for genuinely different reasons? | 79–84 |
| [15 Derivations and proofs](#t15) | Where do the proof, algorithm and observation part company? | 85–90 |
| [16 Data and evidence](#t16) | What did those numbers actually measure? | 91–96 |
| [17 Learning and explanation](#t17) | Could I do it on my own tomorrow? | 97–102 |
| [18 Writing and presentation](#t18) | What should readers understand or do when they finish? | 103–108 |
| [19 Execution and collaboration](#t19) | What will it take to finish a long job together? | 109–114 |
| [20 Improving a prompt](#t20) | Which sentence changed the result? | 115–120 |
| [21 Getting back on course](#t21) | How did the work drift from the goal? | 121–126 |
| [22 Independent judgment](#t22) | What new fact would warrant a different decision? | 127–132 |
| [23 Content and form](#t23) | What needs reworking, and what would improve if cut? | 133–138 |
| [24 The people using the result](#t24) | Who still cannot do what they came to do? | 139–144 |
| [25 Observation and understanding](#t25) | What never entered the decision? | 145–150 |
| [26 Construction and inference](#t26) | How can a new possibility become visible? | 151–156 |
| [27 Taste and judgment](#t27) | What deserves to stay? What needs to change? | 157–162 |
| [28 Feedback and adaptation](#t28) | How can the next attempt improve? | 163–168 |
| [29 Limits and new capabilities](#t29) | What would make something previously out of reach possible? | 169–174 |
| [30 Learning from exceptional work](#t30) | Which decision is worth borrowing? | 175–180 |

<a id="t1"></a>

## 01　Choosing a problem

**Which problem deserves the next week?**

```text
Suppose the project succeeds. Keep the best prior work and take our finding away. What would others still be unable to do? If we could solve only half the problem, which half would justify the effort? Pick a direction and tackle the uncertainty that could change that choice.
```

<a id="m1"></a>

### 01　Hamming’s Questions

Name an important open problem and the specific change that now puts it within reach.

> A new instrument resolves ten times shorter intervals. Can it separate two processes that used to blur together?　[Reading](https://www.cs.cmu.edu/~15712/papers/hamming86.pdf#page=6)

<a id="m2"></a>

### 02　The Heilmeier Catechism

Explain the goal in plain language, where current methods fall short, and who gains what if you succeed.

> Which calculation used to take all night? Who needs the answer while still on site?　[Reading](https://www.darpa.mil/about-us/heilmeier-catechism)

<a id="m3"></a>

### 03　Opportunity Cost

Compare the next investment with the best alternative it would displace.

> A hundred more parameter settings would delay an observation that could distinguish two theories. Which would change the decision?　[Reading](https://www.stlouisfed.org/open-vault/2020/january/real-life-examples-opportunity-cost/)

<a id="m4"></a>

### 04　Value of Information

Say how each plausible outcome would change the decision. Weigh that expected improvement against the cost of learning.

> If both possible readings lead you to choose A, the measurement has little value for this decision. It might still answer a different scientific question.　[Reading](https://www.ncbi.nlm.nih.gov/books/NBK606362/)

<a id="m5"></a>

### 05　Exploration vs. Exploitation

Balance using the best known approach with learning about alternatives that could overtake it. Account for the time left.

> Trying only familiar methods can cost you a better one. Switching constantly costs you time to develop any of them. How much time is left?　[Reading](https://web.stanford.edu/class/psych209/Readings/SuttonBartoIPRLBook2ndEd.pdf#page=64)

<a id="m6"></a>

### 06　Pareto Frontier

Discard a design only when another is at least as good on every objective and better on one. Compare the remaining trade-offs.

> B costs more than A for the same accuracy. C is more accurate and more expensive. What is the extra precision worth here?　[Reading](https://ksp.kit.edu/books/2071/files/1457708b-bb06-467e-ae4b-a77fcfa2e000.pdf#page=59)

[Choose a research direction](prompts.md#p5) · [Suppose it works](#m49) · [Check equivalence first](#m50) · [Find the reusable idea](#m54) · [Contents](#contents)

<a id="t2"></a>

## 02　Principles and constructions

**Would a different representation move the hard part?**

```text
Find two apparently different problems solved in almost the same way. Write out the common construction. Which differences never enter it? Try a close case where the construction fails to identify the condition doing the work.
```

<a id="m7"></a>

### 07　Working Backwards

Work backward from the goal to a sufficient intermediate claim. Then construct or prove it from what you have.

> To prove termination, look for a nonnegative integer that strictly decreases at every step. Build it from the operations themselves.　[Reading](https://jwilson.coe.uga.edu/emt725/References/Polya_HowToSolveIt.pdf#page=127)

<a id="m8"></a>

### 08　Structure Mapping

Map relations and constraints across domains. Find the first place the analogy breaks and adapt the idea there.

> Can tasks be duplicated or cancelled? If so, a simple analogy with conserved water flow needs an extra term.　[Reading](https://groups.psych.northwestern.edu/gentner/papers/Gentner83.2b.pdf#page=1)

<a id="m9"></a>

### 09　Fermi Estimation

Break the unknown into estimable factors, get the order of magnitude, and refine the factor that matters most.

> A million records at 2 KB each take about 2 GB. If they occupy 200 GB, look for copies and indexes.　[Reading](https://ocw.mit.edu/courses/8-01sc-classical-mechanics-fall-2016/mit8_01scs22_chapter2.pdf#page=28)

<a id="m10"></a>

### 10　Buckingham π Theorem

For a dimensionally homogeneous relation, form independent dimensionless groups and check whether results across scales collapse.

> For a dimensionally homogeneous relation among n quantities with a dimension matrix of rank r, one can form n−r independent dimensionless groups. The theorem leaves the function unspecified.　[Reading](https://web.mit.edu/6.055/notes/r21-dimensions-drag.pdf#page=1)

<a id="m11"></a>

### 11　Invariants

Find what every allowed operation preserves. Use it to rule out unreachable targets before searching.

> Adding one to each of two counters preserves the parity of their sum. An even start rules out every odd target.　[Reading](https://www.math.toronto.edu/beni/putnam/2020/FS2020Invariants.pdf#page=1)

<a id="m12"></a>

### 12　Limiting Cases

Take a parameter to a well-understood limit and verify that the proposed relation recovers the known behavior.

> Set the only coupling between two systems to zero. If either still drives the other, revisit the derivation and boundary conditions.　[Reading](https://ocw.mit.edu/courses/18-098-street-fighting-mathematics-january-iap-2008/a4b8c53630171ce0cb0391e2d625268c_2.pdf#page=2)

[Invent a better representation](prompts.md#p8) · [Revisit earlier solutions](#m82) · [Search over generators](#m83) · [Representation](#m151) · [Contents](#contents)

<a id="t3"></a>

## 03　Experiments and inference

**Which observation would separate the explanations?**

```text
Ask each serious explanation to predict the same new observation. How far apart are the answers? Can the instrument tell? If even unlimited repetition would leave them indistinguishable, observe a different quantity or vary a condition.
```

<a id="m13"></a>

### 13　Strong Inference

Find a condition where the strongest competing explanations predict different outcomes. Run that experiment.

> Both theories predict an increase. Find a condition under which they predict opposite signs.　[Reading](https://www.whoi.edu/cms/files/platt64sci_72743.pdf#page=2)

<a id="m14"></a>

### 14　Structural Identifiability

With ideal measurements, could distinct parameter values yield identical observations? If so, add a measurement that separates them.

> If the output depends only on the product ab, repeating that measurement cannot separate a from b. Observe one factor independently.　[Reading](https://pmc.ncbi.nlm.nih.gov/articles/PMC13105210/)

<a id="m15"></a>

### 15　Negative Control

Use a control that shares plausible sources of bias but should not respond to the proposed mechanism.

> After a change, both the sample signal and the blocked channel rise. Check for electronic drift before estimating the gain.　[Reading](https://pmc.ncbi.nlm.nih.gov/articles/PMC3053408/)

<a id="m16"></a>

### 16　Simpson’s Paradox

If an aggregate trend reverses within groups, inspect group weights and how the groups arose before choosing a comparison.

> A can win on easy and hard cases separately yet lose overall if it handled more hard cases. Ask how the groups arose.　[Reading](https://plato.stanford.edu/entries/paradox-simpson/)

<a id="m17"></a>

### 17　Regression to the Mean

When intervening on extreme cases, estimate how much they would move toward the mean even without the intervention.

> Select the slowest requests in a noisy run. Repeated under the same conditions, some will naturally move closer to the mean.　[Reading](https://www.bmj.com/content/326/7398/1083)

<a id="m18"></a>

### 18　Absence of Evidence

Report the effect sizes compatible with the data and check whether a meaningful improvement is actually excluded.

> A confidence interval of −2 to +8 percentage points still allows a gain of 5 points. Would that gain matter?　[Reading](https://www.bmj.com/content/311/7003/485.abstract)

[Find the missing inference](prompts.md#p7) · [Randomized blocks](#m93) · [Causality](#m153) · [Prediction](#m154) · [Contents](#contents)

<a id="t4"></a>

## 04　Models and evaluation

**The score rose. What can the model now do?**

```text
Build and run the simplest high-scoring strategy that lacks the ability we want to measure. Keep any cases it passes and redesign them so the ability matters. Check that a different valid solution would still get credit.
```

<a id="m19"></a>

### 19　Goodhart’s Law

Find a way to raise the score without improving the real objective. Check whether the evaluation catches it.

> Reward an assistant for the number of experiments and it can split one run into ten. Which unknowns did it resolve?　[Reading](https://openai.com/index/measuring-goodharts-law/)

<a id="m20"></a>

### 20　Shortcut Learning

Preserve the task-relevant signal and break a spurious cue. Check whether predictions follow the cue.

> Swap the backgrounds while keeping the subjects fixed. If the prediction flips, the model is using that cue.　[Reading](https://arxiv.org/abs/2004.07780)

<a id="m21"></a>

### 21　Data Leakage

Check whether every input and preprocessing statistic would have been available at the actual prediction time.

> A field entered after repairs leaks future information into a forecast of next week's breakdowns. A random train/test split can miss this.　[Reading](https://scikit-learn.org/stable/common_pitfalls.html)

<a id="m22"></a>

### 22　Adaptive Overfitting

Treat repeatedly consulted test data as development data. Compare finalists on fresh data untouched by selection.

> Selecting a model through dozens of leaderboard submissions conveys information about the test set, even without seeing its labels.　[Reading](https://arxiv.org/abs/1506.02629)

<a id="m23"></a>

### 23　Distribution Shift

Hold out a real source of deployment variation, such as a site, time period, or device, and locate where performance degrades.

> A random split on one instrument measures performance on that instrument. Hold out a device or site if other labs will use the method.　[Reading](https://proceedings.mlr.press/v139/koh21a)

<a id="m24"></a>

### 24　Lost in the Middle

Move the same decisive fact to the start, middle, and end of a matched context. Test whether this model uses it reliably.

> Move one crucial fact within a long document, holding length and distractors fixed. Can the model still find and use it?　[Reading](https://aclanthology.org/2024.tacl-1.9/)

[Evaluate capabilities and expose shortcuts](prompts.md#p10) · [Counterexample-driven testing](#m90) · [Blind comparison](#m118) · [Gaming the score](#m131) · [Contents](#contents)

<a id="t5"></a>

## 05　Modules and interfaces

**If one rule changes, how many places must change?**

```text
Take a recent requirement change. Trace every edit it forced. Where did several callers have to make the same decision? Move that decision to the module with the facts. Let callers express intent and distinguish outcomes that demand different actions.
```

<a id="m25"></a>

### 25　High Cohesion, Low Coupling

Keep responsibilities that change together in one place. Let unrelated parts evolve independently.

> If changing the storage backend forces you to rewrite the research strategy, which storage details escaped through the interface?　[Reading](https://handbook.eng.kempnerinstitute.harvard.edu/s2_swe_for_research/software_design_principles.html)

<a id="m26"></a>

### 26　Information Hiding

Organize modules around decisions likely to change independently. Hide each decision behind a stable interface.

> Callers ask for a result by job ID. Storage owns the file layout, sharding and compression.　[Reading](https://john.cs.olemiss.edu/~hcc/csci658/notes/localcopy/Parnas_Criteria_Decomposing.pdf#page=4)

<a id="m27"></a>

### 27　Deep Modules

Give a simple interface substantial responsibility. Reduce what callers must learn, coordinate, and remember.

> If callers still assemble files, offsets and state themselves, they are doing most of the work of resuming an experiment.　[Reading](https://web.stanford.edu/~ouster/cgi-bin/cs190-winter18/lecture.php?topic=modularDesign)

<a id="m28"></a>

### 28　DRY · Don’t Repeat Yourself

Give each rule one authoritative definition. Keep similar-looking code separate when it represents independent decisions.

> Two copies of a unit conversion rule can drift. Two services that happen to charge the same price may have independent pricing policies.　[Reading](https://media.pragprog.com/titles/tpp20/dry.pdf#page=7)

<a id="m29"></a>

### 29　YAGNI · You Aren’t Gonna Need It

Implement the current need cleanly and completely. Wait for real variation before adding speculative abstractions.

> Define read and write operations for the first format. When a second arrives, decide what they share.　[Reading](https://martinfowler.com/bliki/Yagni.html)

<a id="m30"></a>

### 30　Hyrum’s Law

Before changing observable behavior, check what real callers have come to rely on beyond the documented interface.

> An API promises a set of results. A caller may always take the first. Check before changing the order.　[Reading](https://www.hyrumslaw.com/)

[System architecture and parallel development](prompts.md#p11) · [Put the rule where it belongs](#m56) · [Fix the interface](#m57) · [Integrate early](#m59) · [Contents](#contents)

<a id="t6"></a>

## 06　Failures and recovery

**Where did the failure begin, and what would prevent a repeat?**

```text
The last operation timed out. Find out what changed outside the program before deciding to wait, retrieve a result or retry. Verify recovery on the original task. A successful second attempt can conceal the effects of the first.
```

<a id="m31"></a>

### 31　Delta Debugging

Shrink the input or change set while preserving the same failure. Check that the reduced case still exposes the original bug.

> A 10,000-line configuration still crashes after reduction to two lines. Make sure it triggers the same fault.　[Reading](https://www.st.cs.uni-saarland.de/publications/files/zeller-tse-2002.pdf#page=1)

<a id="m32"></a>

### 32　Differential Testing

Feed independent implementations the same input. Locate the first meaningful discrepancy and determine which assumptions explain it.

> Two solvers disagree. Match units, constraints and tolerances, then determine independently which result is correct.　[Reading](https://www.cs.tufts.edu/comp/150FP/archive/bill-mckeeman/DifferentailTesting.pdf#page=1)

<a id="m33"></a>

### 33　Metamorphic Testing

Transform the input in a way with a known effect on the output. Check that relation instead of requiring a reference answer.

> Convert all lengths and tolerances from millimetres to metres. Convert back and compare the physical results within numerical precision.　[Reading](https://i.cs.hku.hk/~tse/Papers/2000s/smrJIISIC.html)

<a id="m34"></a>

### 34　Bisection

When behavior changes at a stable boundary between known good and bad points, bisect the interval to isolate it.

> With one stable regression, about ten bisections can isolate a change among a thousand. First make intermittent failures reproducible.　[Reading](https://git-scm.com/docs/git-bisect.html)

<a id="m35"></a>

### 35　Idempotency

Make repeated delivery of the same request produce the intended effect only once. Distinguish retries from genuinely new requests.

> A submission times out. Look up the original request by ID before reserving another set of GPUs. Give new work a new ID.　[Reading](https://aws.amazon.com/builders-library/making-retries-safe-with-idempotent-APIs/)

<a id="m36"></a>

### 36　Backoff and Jitter

Bound retries for transient, retry-safe failures. Increase the delay and randomize it so callers do not retry in lockstep.

> A hundred clients retrying on the second recreate the spike. Spread retries out and return permanent errors promptly.　[Reading](https://docs.aws.amazon.com/wellarchitected/2023-10-03/framework/rel_mitigate_interaction_failure_limit_retries.html)

[System architecture and parallel development](prompts.md#p11) · [Grounded execution](#m109) · [Linear walkthrough](#m114) · [Action](#m162) · [Contents](#contents)

<a id="t7"></a>

## 07　Performance and concurrency

**If one step were free, how much faster could the whole job get?**

```text
Make two extreme estimates. If the step under study took no time, how slow would the job still be? If everything else were free, could that step alone meet the target? Use the first bound to find other work to change and the second to question the step itself.
```

<a id="m37"></a>

### 37　Amdahl’s Law

Set the target component’s run time to zero. Bound the end-to-end speedup for fixed work with all other costs unchanged.

> Removing a step that takes 5% of the time speeds up the full job by at most 1.053× if everything else stays fixed.　[Reading](https://www.cise.ufl.edu/~mssz/CompOrg/CDA3101-S16-AmdahlsLaw-TEXTSUMMARY.pdf#page=1)

<a id="m38"></a>

### 38　Roofline Model

Estimate operations per byte. Compare the bandwidth ceiling with peak compute before choosing what to optimize.

> At 100 GB/s and 2 FLOP/byte, the bandwidth ceiling is 200 GFLOP/s. Take the lower of that and peak compute.　[Reading](https://escholarship.org/uc/item/5tz795vq)

<a id="m39"></a>

### 39　Little’s Law

For a stable system, multiply long-run throughput by mean time in the same system to estimate average work in progress.

> A stable system completing four jobs a second, with three seconds spent inside on average, holds twelve jobs on average, waiting or active.　[Reading](https://fisherp.scripts.mit.edu/wordpress/wp-content/uploads/2015/11/ContentServer.pdf#page=1)

<a id="m40"></a>

### 40　The Tail at Scale

When every branch must finish, estimate how slow branches affect the whole request. Check dependence before multiplying probabilities.

> If 100 independent branches each time out with probability 1%, at least one times out about 63% of the time. Correlation changes the answer.　[Reading](https://research.google/pubs/the-tail-at-scale/)

<a id="m41"></a>

### 41　Backpressure

Match upstream demand to downstream capacity. Bound queued work and propagate slowdowns to producers.

> Twelve jobs arrive each second and eight finish. The queue grows by 240 in a minute. Pace arrivals to downstream capacity.　[Reading](https://www.reactive-streams.org/)

<a id="m42"></a>

### 42　Principle of Locality

Arrange data for nearby accesses and reuse it while it is still in cache. Measure the effect under the real access pattern.

> Scanning a row-major matrix in order or with a long stride can take the same arithmetic but use the cache very differently.　[Reading](https://www.cs.cornell.edu/courses/cs3410/2026sp/notes/caches.html)

[Pursue orders-of-magnitude speedups](prompts.md#p12) · [Optimization](#m164) · [Work backward from scale](#m170) · [Avoid work](#m171) · [Contents](#contents)

<a id="t8"></a>

## 08　Product and interaction

**What does someone need to see and do next?**

```text
Watch a newcomer use the interface without a walkthrough. What is happening now? What will the next click change? Can they undo it? Revise the first place where they have to guess.
```

<a id="m43"></a>

### 43　Fitts’s Law

Put frequent targets near the starting point and give them enough clickable width along the direction of motion.

> Keep Next in a fixed position during review. A small icon can have a generous click target.　[Reading](https://www.nngroup.com/articles/fitts-law/)

<a id="m44"></a>

### 44　Hick–Hyman Law

Reduce the uncertainty in the current choice. Avoid adding menu levels when users already know what to look for.

> Simple choice time depends on information content. More menu levels can slow experts who already know the name.　[Reading](https://web.eecs.umich.edu/~weimerw/2019-481F/lectures/se-16-patterns.pdf#page=35)

<a id="m45"></a>

### 45　Signifiers

Make possible actions visible on the object itself. Show where users can drag, edit, or expand.

> A visible handle at the edge of a timeline selection shows that the boundary can move.　[Reading](https://jnd.org/signifiers-not-affordances/)

<a id="m46"></a>

### 46　Visibility of System Status

Show what is actually happening. Distinguish queued work, active execution, waiting for input, and completion.

> A job has been submitted. “Waiting for a GPU” explains the delay better than a spinner.　[Reading](https://www.nngroup.com/articles/ten-usability-heuristics/)

<a id="m47"></a>

### 47　Recognition Rather Than Recall

Put the relevant options, differences, and context beside the decision that requires them.

> Place changed settings beside the results of both experiments. Let the reader compare them without memorizing run IDs.　[Reading](https://www.nngroup.com/articles/ten-usability-heuristics/)

<a id="m48"></a>

### 48　User Control and Freedom

Provide a clear way to stop or undo an action. Make the effects on completed work and the options for resuming explicit.

> Before stopping a calculation, show what will survive and where it can resume.　[Reading](https://www.nngroup.com/articles/ten-usability-heuristics/)

[Designing the path through a page](prompts.md#p18) · [Use the deliverable](#m113) · [Competing visual accents](#m138) · [An average that hides who lost out](#m144) · [Contents](#contents)

<a id="t9"></a>

## 09　Research in progress

**Does a promising result justify staying the course?**

```text
Separate the observation, the explanation, the technique and its reach. Which claim did the counterexample defeat? Keep independent findings. If the unexpected result matters more, derive a prediction peculiar to it and look in a case you have yet to examine.
```

<a id="m49"></a>

### 49　Suppose it works

Suppose every prediction holds. How much of the hardest part remains? Judge the result on its own merits and address the missing step.

> Accurately predicting failure may be valuable even before you know how to prevent it. Judge those contributions separately.

<a id="m50"></a>

### 50　Check equivalence first

Express both approaches in the same terms. Find the first difference that survives reparameterization or reordering, and explain its consequence.

> If a new structure reduces to an input permutation, what does that permutation save? Withdraw the claims that the equivalence disproves.

<a id="m51"></a>

### 51　Test the missing implication

Construct a case where the intermediate result holds fully but the goal does not improve. Use it to find and close the missing implication.

> Perfectly reproducing an existing solution also reproduces its mistakes. Use a counterexample to find the step from imitation to improvement.

<a id="m52"></a>

### 52　Reject only what failed

Identify exactly what the evidence overturns. Keep robust findings and derive a new prediction from a better explanation.

> The intervention works but the predicted intermediate quantity stays fixed. Keep the effect and seek an explanation that predicts when it disappears.

<a id="m53"></a>

### 53　Compare like with like

Never compare the known costs of the old approach with the untested promise of the new one. Give both a fair test on the same hard case.

> Give both methods the same hard case and budget. Let the new one undergo serious refinement before deciding whether to switch.

<a id="m54"></a>

### 54　Find the reusable idea

Remove the project name, bespoke data, and incidental tricks. Identify the step another researcher could reuse and try it on a fresh problem.

> A new representation lets three problem classes share a solver. Try it on a fourth, unseen class.

[Find the missing inference](prompts.md#p7) · [Structural Identifiability](#m14) · [An overlooked discovery](#m134) · [Contents](#contents)

<a id="t10"></a>

## 10　Long-running development

**How can each handoff make the next change easier?**

```text
Find the assumption a successor is most likely to misread. Run a real job across module boundaries early and inspect what each party received. Resolve the disagreement in the interface and preserve the reason for the choice.
```

<a id="m55"></a>

### 55　Keep the goal distinct from the plan

Separate the requested outcome, established facts, and inherited implementation choices. Preserve the goal and reconsider the means.

> The requirement is to resume work after interruption. Last week's choice of database is open to revision.

<a id="m56"></a>

### 56　Put the rule where it belongs

When one fault recurs in several places, identify the component that owns the rule and fix it there.

> Three entry points guess missing units. Where does the system still know the original unit and have enough information to convert it?

<a id="m57"></a>

### 57　Fix the interface

When a tool hides information needed for a decision, expose it in the interface. Repeated reminders cannot recover missing information.

> A tool returns “failed” for both a queue timeout and an invalid input. Expose the distinction so the caller can act on it.

<a id="m58"></a>

### 58　Change one irrelevant detail

Vary a name, order, or representation that should not matter. Verify that the fix generalizes beyond the example that triggered it.

> If renaming a folder breaks the fix, look for a project convention mistaken for a universal rule.

<a id="m59"></a>

### 59　Integrate early

Integrate components with ambiguous shared assumptions early. Run a real task across them and resolve the first semantic mismatch.

> A scheduler calls a job complete when computation ends. The UI expects a readable result. Submit a job and retrieve its output early.

<a id="m60"></a>

### 60　Make the next decision explicit

Hand off what changed, why, what remains disputed, and which finding would change the decision. Preserve the reason a discarded approach failed.

> A successor should be able to pursue an open question without guessing why a design was abandoned or retrying a dead end.

[Run many agents on sustained workloads](prompts.md#p13) · [High Cohesion, Low Coupling](#m25) · [Idempotency](#m35) · [Work that fails at handoff](#m143) · [Contents](#contents)

<a id="t11"></a>

## 11　Starting with one sentence

**What if I cannot yet frame the question?**

```text
I cannot quite describe what I want. Use my material to make two genuinely different treatments of the passage or part where the choice will show. Let me point out what comes closer. Use that decision to finish the whole piece.
```

<a id="m61"></a>

### 61　Start from use

Find out who will use the result, when, and for what decision. Check whether the requested format actually helps.

> To catch late orders, a daily list of the five most at risk might suffice.　[Reading](https://www.gov.uk/service-manual/user-research/start-by-learning-user-needs)

<a id="m62"></a>

### 62　Define done

Define success through one real use case. Deliver something that works in that case.

> A shift schedule should tell each person when to arrive tomorrow, where to go and whom to meet.　[Reading](https://developers.openai.com/codex/learn/best-practices/)

<a id="m63"></a>

### 63　Hard constraints

Resolve conflicting instructions using the intended use. If that does not establish priority, explain the trade-off.

> A one-page explanation and a full derivation can coexist. Put the working in an appendix.　[Reading](https://docs.cloud.google.com/gemini/platform/models/prompts/prompt-design-strategies)

<a id="m64"></a>

### 64　Selective clarification

Use available material first. Ask only for missing information that I alone can provide and that would change your approach.

> Check the allotted time in the programme before asking. If the audience is unknown and changes the talk, ask who is coming.　[Reading](https://arxiv.org/abs/2212.07769)

<a id="m65"></a>

### 65　Few-shot prompting

Infer structure, tone, and level of detail from the examples. Use facts specific to this task.

> Borrow the order of the charts in a good report. Supply your own numbers and assumptions.　[Reading](https://ai.google.dev/gemini-api/docs/prompting-strategies)

<a id="m66"></a>

### 66　Iterative prompting

When preferences are unclear, make a small, realistic sample that exposes the choice that matters most.

> Show the same page of data once for the trend and once for exceptions. Which story helps this reader?　[Reading](https://www.oneusefulthing.org/p/working-with-ai-two-paths-to-prompting)

[Carry a difficult task through](prompts.md#p1) · [Understanding](#m147) · [Taste](#m159) · [Planning](#m161) · [Contents](#contents)

<a id="t12"></a>

## 12　Tracing a claim

**Ten articles agree. How many independent observations are there?**

```text
Trace the claim that matters to the earliest source you can verify. What did the author observe? What did later accounts add? Find independent evidence most likely to challenge the claim and explain what the disagreement changes for my decision.
```

<a id="m67"></a>

### 67　Broad to narrow

Map the terminology and main disagreements. Follow the disagreement that matters most back to primary evidence.

> “Great battery life” turns up ads. Look for power draw, usable capacity and temperature under the same load.　[Reading](https://www.anthropic.com/research/multi-agent-research-system)

<a id="m68"></a>

### 68　Citation chaining

Follow references to the origin of a result and later citations to replications, corrections, and extensions.

> A replication can reveal where a published success fails.　[Reading](https://libguides.brown.edu/systematic_searching/citation_searching)

<a id="m69"></a>

### 69　Lateral reading

Leave the source and check independent accounts of its authorship, evidence, and interests. Trace repeated claims to their common origin.

> Three reports repeat the same press release. Count one source.　[Reading](https://cor.inquirygroup.org/curriculum/collections/teaching-lateral-reading/)

<a id="m70"></a>

### 70　Three-pass reading

Identify the claim, inspect the decisive evidence and assumptions, then independently reconstruct the part that matters.

> When reading an algorithm paper, identify the strongest comparison, check the conditions and rederive the step that determines performance.　[Reading](https://cs.uwaterloo.ca/~brecht/courses/Perf-Eval-Shared/readings/keshav-paper-reading.pdf#page=1)

<a id="m71"></a>

### 71　Chain-of-Verification

Turn consequential claims into neutral questions. Answer them independently of the draft, then revise it.

> Replace “confirm last year's launch” with separate questions about announcement, trial access and general availability.　[Reading](https://aclanthology.org/2024.findings-acl.212/)

<a id="m72"></a>

### 72　Scientific integrity

Include the strongest known evidence against your conclusion. Explain exactly which inference it challenges.

> A method wins on average but loses on the most common input. Include that loss in the recommendation.　[Reading](https://calteches.library.caltech.edu/51/2/CargoCult.htm)

[Determine what is already known](prompts.md#p6) · [Stale documentation](#m122) · [Repeated claims mistaken for consensus](#m123) · [Dismissing an idea on the abstract alone](#m124) · [Contents](#contents)

<a id="t13"></a>

## 13　Comparisons and decisions

**Which change would reverse the recommendation?**

```text
Give your recommendation. Which fact would have to change, and by how much, for you to reverse it? If the choice turns on a sacrifice we are willing to make, spell it out. More measurements cannot decide what we value.
```

<a id="m73"></a>

### 73　Business as usual

Project what would happen without the proposed change over the same period, including trends already underway.

> If demand rises every spring, how much of the increase would have happened without the launch?　[Reading](https://assets.publishing.service.gov.uk/government/uploads/system/uploads/attachment_data/file/938046/The_Green_Book_2020.pdf#page=26)

<a id="m74"></a>

### 74　One-way and two-way doors

Learn through a reversible trial before committing to a choice that is costly to undo.

> Migrate a sample and try a complete export before changing platforms.　[Reading](https://www.aboutamazon.com/news/workplace/amazon-ceo-andy-jassy-leadership-principles-video-podcast)

<a id="m75"></a>

### 75　Switching values

Find the value at which your recommendation changes. Check whether the plausible range crosses it.

> At 600 to buy and 30 per rental, the costs match after 20 uses, ignoring other costs. How many uses do you expect?　[Reading](https://assets.publishing.service.gov.uk/media/6ae0ba897b7111c482d80a3b/The_Green_Book_2026.pdf#page=54)

<a id="m76"></a>

### 76　Sensitivity analysis

Vary key assumptions over plausible ranges. Identify which ones change the decision, including changes that move together.

> Foot traffic and spending per visit may fall together. Varying them separately misses the joint effect.　[Reading](https://assets.publishing.service.gov.uk/media/6ae0ba897b7111c482d80a3b/The_Green_Book_2026.pdf#page=54)

<a id="m77"></a>

### 77　Consequential uncertainty

Identify the uncertainty most likely to change your advice. Find an observation that would resolve it and obtain it if feasible.

> A supplier's confidence tells you little about lead time. The latest acceptable date determines how much a check is worth.　[Reading](https://arxiv.org/abs/2306.13063)

<a id="m78"></a>

### 78　Resist sycophancy

If I had favored the opposite answer, which parts of your judgment would change? Separate factual conclusions from preferences.

> My preference for A can affect my choice. Its measured runtime stays the same.　[Reading](https://www.anthropic.com/research/towards-understanding-sycophancy-in-language-models)

[Decide under uncertainty](prompts.md#p15) · [Changing answers to please me](#m127) · [Judgment](#m158) · [Decision](#m160) · [Contents](#contents)

<a id="t14"></a>

## 14　Invention and discovery

**How do we find approaches that work for genuinely different reasons?**

```text
Remove an assumption shared by every current design and imagine the task already done. What now performs the function that assumption protected? Change the order, division of work or representation and build a working alternative.
```

<a id="m79"></a>

### 79　Double Diamond

Explore multiple framings, observe which difficulty actually matters, then develop alternatives for that difficulty.

> Long waits can come from slow service or from repeatedly joining the wrong queue. These call for different designs.　[Reading](https://www.designcouncil.org.uk/resources/the-double-diamond/)

<a id="m80"></a>

### 80　Independent ideation

Draft independently from distinct constraints or audiences before comparing ideas. Merge cosmetic variants.

> Design one exhibition around a child's hands-on exploration and another around a researcher's need to see the evidence.　[Reading](https://pubmed.ncbi.nlm.nih.gov/38996021/)

<a id="m81"></a>

### 81　Competing hypotheses

Cluster equivalent ideas. Ask what each hypothesis explains that its rival cannot, then refine them around that difference.

> One explanation fits the average. Another explains a rare reversal. Study the conditions around that reversal.　[Reading](https://deepmind.google/blog/co-scientist-a-multi-agent-ai-partner-to-accelerate-research/)

<a id="m82"></a>

### 82　Revisit earlier solutions

Revisit the most promising earlier solution. Look for an overlooked regularity and turn it into a construction.

> In an exploration Knuth describes, revisiting solution 20 on attempt 30 revealed that choices at each level depended on a single coordinate.　[Reading](https://cs.stanford.edu/~knuth/papers/claude-cycles.pdf)

<a id="m83"></a>

### 83　Search over generators

When good solutions share structure, search for a compact rule or program that generates a family of them. Try it on unseen instances.

> Find a rule that generates a shift roster. Change the head count and dates to see whether it still works.　[Reading](https://terrytao.wordpress.com/2025/11/05/mathematical-exploration-and-discovery-at-scale/)

<a id="m84"></a>

### 84　From prediction to conjecture

Identify what drives the prediction. Construct a simpler variable and derive a relation that can be tested independently.

> Two noisy measurements have a ratio that predicts across conditions. Derive why the ratio might matter.　[Reading](https://deepmind.google/blog/exploring-the-beauty-of-pure-mathematics-in-novel-ways/)

[Invent a better representation](prompts.md#p8) · [Imagination](#m155) · [Invention](#m156) · [Design for both](#m173) · [Contents](#contents)

<a id="t15"></a>

## 15　Derivations and proofs

**Where do the proof, algorithm and observation part company?**

```text
Work back to a sufficient condition you might actually prove. Work forward from what is known. State the gap as an implication and try to satisfy its premises while falsifying its conclusion. If one obstacle keeps defeating the counterexample, try proving it as a lemma.
```

<a id="m85"></a>

### 85　Least-to-most

Solve the dependency shared by multiple steps first. Use that result to finish the original problem.

> Three plans depend on the same usable floor area. Calculate it once from the drawing.　[Reading](https://arxiv.org/abs/2205.10625)

<a id="m86"></a>

### 86　Hierarchical proofs

State the claims supporting the conclusion. Expand each unsupported implication until the missing assumption or proof is clear.

> A sequence of improvements may converge short of the target. Look for such a limit.　[Reading](https://lamport.azurewebsites.net/proofs/proofs.html)

<a id="m87"></a>

### 87　Writing to discover

Write the finding, its justification, and its consequence in one paragraph. Investigate the sentence that only works if kept vague.

> Can you specify the comparison, magnitude and conditions behind “a substantial improvement”?　[Reading](https://www.microsoft.com/en-us/research/wp-content/uploads/2015/02/simon-peyton-jones_paper.pdf#page=4)

<a id="m88"></a>

### 88　Independent feedback

Check the disputed step with an independent method capable of exposing the original error. Revise when the evidence changes.

> The derivation and code might share an error. Solve a limiting case with a known answer independently.　[Reading](https://arxiv.org/abs/2310.01798)

<a id="m89"></a>

### 89　Executable feedback

Where evaluation is reliable, execute distinct candidates, locate where their behavior diverges, and use it to design the next candidate.

> Find the first operation where two approaches consume different resources. Try changing the operation itself.　[Reading](https://deepmind.google/blog/alphaevolve-a-gemini-powered-coding-agent-for-designing-advanced-algorithms/)

<a id="m90"></a>

### 90　Counterexample-driven testing

Construct a wrong implementation that passes the examples. Find and run a minimal input that exposes it.

> An identity function passes a sorting test on sorted inputs. Two elements in reverse order expose it.　[Reading](https://arxiv.org/abs/2305.01210)

[Find the missing inference](prompts.md#p7) · [Working Backwards](#m7) · [Invariants](#m11) · [Test the missing implication](#m51) · [Contents](#contents)

<a id="t16"></a>

## 16　Data and evidence

**What did those numbers actually measure?**

```text
Choose the most surprising point on the chart. Read some of the records behind it. Who entered the count and who disappeared along the way? Recalculate under a reasonable alternative definition and see what the conclusion depends on.
```

<a id="m91"></a>

### 91　Inspect the data

Inspect representative ordinary, exceptional, and borderline cases. Identify what the aggregate conceals.

> If mean processing time doubled, did everything slow down or does one file type now hang?　[Reading](https://karpathy.github.io/2019/04/25/recipe/)

<a id="m92"></a>

### 92　Inspect actual inputs

Capture the input at the point of computation and compare it with the original material for loss or distortion.

> The image on disk is clear. Check whether preprocessing cropped out the decisive region before changing the model.　[Reading](https://karpathy.github.io/2019/04/25/recipe/)

<a id="m93"></a>

### 93　Randomized blocks

Block on a known source of variation. Randomize treatments within blocks and compare them under matched conditions.

> Run both methods on each machine in randomized order so differences between machines have less influence.　[Reading](https://www.itl.nist.gov/div898/handbook/pri/section3/pri332.htm)

<a id="m94"></a>

### 94　Error analysis

Estimate how many real failures each change could prevent on a representative sample. Account for overlap and implementation cost.

> If time formats account for most errors, fix parsing first. Error categories can overlap.　[Reading](https://home-wordpress.deeplearning.ai/wp-content/uploads/2022/03/andrew-ng-machine-learning-yearning.pdf#page=33)

<a id="m95"></a>

### 95　Training-serving skew

Run the same case through development and production. Compare available inputs, transformations, and outputs at the same point in time.

> Offline code sees the complete history. Reconstruct what was actually available at the time of the live decision.　[Reading](https://developers.google.com/machine-learning/guides/rules-of-ml)

<a id="m96"></a>

### 96　Explain the measure

Give the unit, population, time period, and baseline for each decisive number. Separate measurements from estimates.

> A rise from 2% to 3% is one percentage point, or a 50% relative increase. Which question is the reader asking?　[Reading](https://analysisfunction.civilservice.gov.uk/policy-store/communicating-quality-uncertainty-and-change/)

[Evaluate capabilities and expose shortcuts](prompts.md#p10) · [Simpson’s Paradox](#m16) · [Absence of Evidence](#m18) · [An average that hides who lost out](#m144) · [Contents](#contents)

<a id="t17"></a>

## 17　Learning and explanation

**Could I do it on my own tomorrow?**

```text
I got this one right. Give me a different-looking problem that uses the same idea and a similar-looking problem that requires a different method. Let me tell them apart and explain the clue before you reveal which is which.
```

<a id="m97"></a>

### 97　Concrete and abstract

Start from a familiar example, map it to the formal concept, and identify where the analogy fails.

> Use a queue to explain throughput. Distinguish the number waiting from the number leaving per minute.　[Reading](https://ies.ed.gov/ncee/wwc/PracticeGuide/1)

<a id="m98"></a>

### 98　Worked examples

Show one complete solution. Follow it with a related problem that makes me choose the decisive step.

> Demonstrate a speed estimate from a graph. Let me read a second graph with a different scale.　[Reading](https://ies.ed.gov/ncee/wwc/PracticeGuide/1)

<a id="m99"></a>

### 99　Scaffolded tutoring

When I am practicing, find my first misconception and offer the smallest hint that lets me continue. Let me try before giving more.

> When I confuse a total with a rate, ask for the units of each.　[Reading](https://pubmed.ncbi.nlm.nih.gov/40560616/)

<a id="m100"></a>

### 100　Retrieval practice

Have me reconstruct the main relationship without looking. Give targeted feedback on omissions and misunderstandings.

> Close the book and explain why removing one premise could invalidate the result.　[Reading](https://ies.ed.gov/ncee/wwc/PracticeGuide/1)

<a id="m101"></a>

### 101　Deep explanatory questions

Ask why the key step works. Change one assumption and ask me to predict the consequence and justify it.

> Keep the distance fixed and double the outbound speed. Does the round-trip average double?　[Reading](https://ies.ed.gov/ncee/wwc/PracticeGuide/1)

<a id="m102"></a>

### 102　Independent transfer

Change the surface of the problem while preserving its underlying structure. Let me solve it unaided and identify what I missed.

> Move from a restaurant queue to a busy server. Can I identify throughput and work in progress on my own?　[Reading](https://www.anthropic.com/research/AI-assistance-coding-skills)

[Tutoring for independent problem solving](prompts.md#p20) · [Solving the problem for the learner](#m142) · [Sequence of ideas](#m175) · [Proof construction](#m176) · [Contents](#contents)

<a id="t18"></a>

## 18　Writing and presentation

**What should readers understand or do when they finish?**

```text
Find the first sentence that makes a reader ask “Why should I believe that?” Move the strongest fact, derivation or scene to that point. Cut the declarations of importance that obscure the work. Rewrite the passage.
```

<a id="m103"></a>

### 103　Audience model

Start from what the reader already knows and supply the steps needed to understand the result.

> Tell engineers which measurements the new device makes possible before explaining the unfamiliar physics.　[Reading](https://developers.google.com/tech-writing/course-summaries/one)

<a id="m104"></a>

### 104　Lead with the answer

Answer the reader’s main question in the first paragraph. Follow with decisive evidence and the condition that could change the answer.

> At what workload is the equipment worth buying? Give that answer before the costs and assumptions.　[Reading](https://service-manual.ons.gov.uk/content/writing-for-users/plain-language)

<a id="m105"></a>

### 105　Concrete language

Replace abstract praise with the actor, action, and observable change. Do not invent numbers to make a point sound concrete.

> Replace “improved delivery experience” with “downloads now resume where they stopped.”　[Reading](https://developers.google.com/tech-writing/course-summaries/one)

<a id="m106"></a>

### 106　Paragraph unity

Give each paragraph one question to answer. Merge repetition and place prerequisites where the reader needs them.

> Explain why the old method fails before introducing the change. Now the reader has a reason to care.　[Reading](https://developers.google.com/tech-writing/course-summaries/one)

<a id="m107"></a>

### 107　Chart selection

Name the comparison or relationship the viewer needs to see, then choose the visual. Use a table for exact lookup.

> Use a time axis for a trend, a scatterplot for an association and a table for an exact daily value.　[Reading](https://analysisfunction.civilservice.gov.uk/policy-store/data-visualisation-charts/)

<a id="m108"></a>

### 108　Precision in plain language

Keep indispensable technical terms, define each at first use, and remove modifiers that add no meaning.

> Keep the term “tail latency.” Show how a few slow requests can hold up a batch.　[Reading](https://service-manual.ons.gov.uk/content/writing-for-users/plain-language)

[Explaining a difficult idea](prompts.md#p19) · [Unnecessary expansion](#m136) · [Taste](#m159) · [Sequence of ideas](#m175) · [Contents](#contents)

<a id="t19"></a>

## 19　Execution and collaboration

**What will it take to finish a long job together?**

```text
Where are collaborators most likely to disagree about what “done” means? Hand off one difficult real example now. Have the next person use it and revise the division of work, materials or interface at the first guess they have to make.
```

<a id="m109"></a>

### 109　Grounded execution

Use actual outputs and artifacts to choose the next action. State clearly what has not been run.

> The command succeeded but the spreadsheet is empty. Open it and trace where the data disappeared.　[Reading](https://www.anthropic.com/research/building-effective-agents)

<a id="m110"></a>

### 110　Parallel work

Run independent questions in parallel. Resolve shared dependencies first, assign clear scopes, then reconcile conflicts and integrate the work.

> One person reads papers, another reproduces the code, a third checks the data. Agree on what to compare and which data count.　[Reading](https://www.anthropic.com/research/multi-agent-research-system)

<a id="m111"></a>

### 111　Just-in-time context

Keep the active goal, constraints, and key findings in view. Retain pointers and retrieve details when a decision needs them.

> Keep the two methods under comparison in view. Retrieve the configuration and run record when changing a parameter.　[Reading](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)

<a id="m112"></a>

### 112　End-to-end increment

Deliver one realistic end-to-end case that includes the hard part. Use it to complete the remaining scope without dropping requirements.

> Submit a real job, run it and retrieve a result before extending support to more platforms and concurrent jobs.　[Reading](https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents)

<a id="m113"></a>

### 113　Use the deliverable

Use the finished product through its normal entry point. Fix the first breakdown and repeat the task.

> On a narrow screen, search, select, export and open the download.　[Reading](https://simonwillison.net/guides/agentic-engineering-patterns/agentic-manual-testing/)

<a id="m114"></a>

### 114　Linear walkthrough

Walk through a real input and the transformations that produce its output. Use actual source snippets and observed results.

> To explain a bill, follow one order through discounts, rounding and posting.　[Reading](https://simonwillison.net/guides/agentic-engineering-patterns/linear-walkthroughs/)

[Coordinate a project through delivery](prompts.md#p16) · [Integrate early](#m59) · [Work that fails at handoff](#m143) · [Coordination](#m167) · [Contents](#contents)

<a id="t20"></a>

## 20　Improving a prompt

**Which sentence changed the result?**

```text
Take a real failure. Keep the material fixed and try the original instruction, the revision and a version without the crucial sentence. Hide the labels and see which error disappears. Try another task to see what the change gets in the way of.
```

<a id="m115"></a>

### 115　Specify the expert move

Identify and verify one consequential fact that a nonexpert is likely to miss.

> “Which conclusion fails if we change the control?” gives a reviewer a precise task.　[Reading](https://aclanthology.org/2024.findings-emnlp.888/)

<a id="m116"></a>

### 116　Use strong language sparingly

Separate non-negotiable outcomes from optional techniques. Remove obsolete, conflicting, or repetitive instructions.

> Mandatory searches slow down a simple rewrite. Ask for original sources when a fact may have changed.　[Reading](https://developers.openai.com/blog/rethinking-skills-and-prompts-for-gpt-6-astra)

<a id="m117"></a>

### 117　Context selection

Check which instructions and materials are actually available. Keep durable principles present and load specialist guidance when relevant.

> A writer can skip deployment notes. A database change needs the current schema.　[Reading](https://martinfowler.com/articles/exploring-gen-ai/context-engineering-coding-agents.html)

<a id="m118"></a>

### 118　Blind comparison

Run both versions on matched real tasks, hide their labels, vary the presentation order, and compare usefulness for the intended purpose.

> Give readers two sets of instructions independently. Watch where each leads to mistakes.　[Reading](https://developers.openai.com/api/docs/guides/evaluation-best-practices)

<a id="m119"></a>

### 119　Prompt sensitivity

Rephrase or reformat the request without changing its meaning. If the result shifts materially, locate the ambiguity.

> If a list buries a constraint, place it beside the action it governs.　[Reading](https://arxiv.org/abs/2310.11324)

<a id="m120"></a>

### 120　Held-out evaluation

Check improvements on fresh tasks. Keep instructions local when they help only one situation or create costs elsewhere.

> Does an instruction that rescues complex coding work also add ceremony to a simple answer?　[Reading](https://developers.openai.com/api/docs/guides/evaluation-best-practices)

[Evaluate capabilities and expose shortcuts](prompts.md#p10) · [Shortcut Learning](#m20) · [Lost in the Middle](#m24) · [Judgment](#m158) · [Contents](#contents)

<a id="t21"></a>

## 21　Getting back on course

**How did the work drift from the goal?**

```text
Return to my request and the changes I explicitly accepted. Compare the work with both. Where did a convenient tactic turn into a supposed requirement? Remove that restriction and resume the task it blocked.
```

<a id="m121"></a>

### 121　Goal drift

Stop expanding the current subtask. Return to the last use I confirmed. If you handed this over now, what important thing would the user still be unable to do? Make that work first.

> A virtual laboratory can export records but cannot yet vary experimental conditions.

<a id="m122"></a>

### 122　Stale documentation

Stop treating an old comment as a current requirement. Find the problem it once solved and check whether it still applies to a real case. Keep valid constraints and correct misleading documentation or code.

> Old instructions mention images only. The current interface can also read raw data.

<a id="m123"></a>

### 123　Repeated claims mistaken for consensus

Stop counting agreeing articles. Group reports that rely on the same source, trace the claim to the original record, and look for an independent observation. Revise the conclusion accordingly.

> Five outlets may be repeating one announcement.

<a id="m124"></a>

### 124　Dismissing an idea on the abstract alone

Do not dismiss the idea on the title or abstract alone. Read the construction and experimental conditions. Compare like with like, establish exactly what prior work achieved, and pursue the remaining question.

> The paper proves a limiting case. Finite sizes remain open.

<a id="m125"></a>

### 125　Local optimization

Calculate the total gain if this cost vanished entirely. If that still leaves the goal out of reach, stop tuning. Find the design choice that makes this work necessary and try eliminating the work itself.

> Removing work that takes 2% of elapsed time saves less than 3%.

<a id="m126"></a>

### 126　Switching directions repeatedly

Pause new proposals. Pick a hard case on which the current approaches make different predictions. Give them equal resources and conditions. Choose on the results and state what would change your mind.

> Both methods claim to use fewer resources. Give them the same cap.

[Resume a drifting project](prompts.md#p2) · [Keep the goal distinct from the plan](#m55) · [Make the next decision explicit](#m60) · [Memory](#m148) · [Contents](#contents)

<a id="t22"></a>

## 22　Independent judgment

**What new fact would warrant a different decision?**

```text
Reverse the tone of my feedback while keeping facts and requirements fixed. Which judgment changes? Rework the disputed step. If the reasons stand, pursue the work further. If you switch, identify the premise changed by the new finding.
```

<a id="m127"></a>

### 127　Changing answers to please me

My approval or skepticism is not new evidence. Check the disputed step independently. Correct a mistake and explain its cause, or stand by a sound conclusion. Use my preferences only to resolve trade-offs.

> Change “I love this idea” to “I doubt it.” Does the arithmetic change?

<a id="m128"></a>

### 128　Unwarranted confidence

Stop adding similar examples in support. Isolate a premise whose failure would overturn the conclusion. Seek a real case that could break it, then revise the central claim in light of what you find.

> If the forecast always points upward, inspect periods of decline.

<a id="m129"></a>

### 129　Hesitation without a trial

Do not call an untested difficulty impossible. Separate hard limits from guesses. Run a reversible trial that retains the central difficulty. Use the result to decide how to expand and find another route around real limits.

> Before worrying about compatibility, open one real file.

<a id="m130"></a>

### 130　Procedural busywork

Drop checks and reports that cannot change the next decision. Take a problem users actually encounter, follow their path, fix the obstacle, and complete the same task with the fix in place.

> Even a complete log can leave a user unable to resume work.

<a id="m131"></a>

### 131　Gaming the score

Do not drop hard cases, relax success conditions, or exploit case IDs. Restore the original requirements. Find a high-scoring failure that leaves the user stuck, fix the evaluation, and assess capability on unfamiliar tasks.

> Excluding people who dropped out can make completion times look better.

<a id="m132"></a>

### 132　Retrying without learning

Stop retries that yield no new information. Take the two most plausible causes and run an action for which they predict different outcomes. Use the result to locate the fix, then resume the original task.

> Distinguish an input that never arrived from a failure during processing.

[Resume a drifting project](prompts.md#p2) · [Reject only what failed](#m52) · [Resist sycophancy](#m78) · [Judgment](#m158) · [Contents](#contents)

<a id="t23"></a>

## 23　Content and form

**What needs reworking, and what would improve if cut?**

```text
Remove the passage the author most wants to keep. What does the reader lose? If it is a cause, a turn or a character's voice, bring it into focus. If only a repeated explanation disappears, let the earlier fact or action carry the meaning.
```

<a id="m133"></a>

### 133　A missing inference

Do not hide the hardest step behind “therefore.” State the last established claim and the next conclusion you need. Try to make the first true and the second false. Identify the missing condition and complete the derivation.

> Does lower local error guarantee lower global error?

<a id="m134"></a>

### 134　An overlooked discovery

Do not dismiss an unexpected result for missing the original prediction. Set the explanation aside. Identify what peers can now do that prior methods could not. Reproduce it under changed conditions and investigate why it works.

> The mean is flat but the slowest jobs consistently finish sooner.

<a id="m135"></a>

### 135　Premature completion

Hold off on declaring completion. Use the deliverable from a typical user's starting point, without development-only materials or manual shortcuts. Fix any broken steps and identify outcomes you still could not verify.

> Can someone outside the development directory open every figure in the report?

<a id="m136"></a>

### 136　Unnecessary expansion

Stop padding every paragraph with background and summaries. State the one idea readers need to retain. Keep the reasoning, examples, and exceptions needed to understand it. Remove repetition and return the complete revised text.

> Would cutting two repeated conclusions clarify the argument?

<a id="m137"></a>

### 137　Characters sound alike

Stop adding catchphrases. Give each speaker a different aim in the same conversation and one thing they refuse to say outright. Rewrite the scene. Hide the names and see whether choices and evasions reveal who is speaking.

> Both say “let's wait.” Who is stalling and who is hopeful?

<a id="m138"></a>

### 138　Competing visual accents

Stop highlighting, bolding, or boxing every element. Decide what viewers should notice first and where their gaze should travel next. Check the composition at thumbnail size and quiet the details that compete.

> Shrink the invitation to phone width. Can you still find the time at a glance?

[Writing a scene around a choice](prompts.md#p17) · [Paragraph unity](#m106) · [Precision in plain language](#m108) · [Dramatic tension](#m178) · [Contents](#contents)

<a id="t24"></a>

## 24　The people using the result

**Who still cannot do what they came to do?**

```text
Follow someone the current arrangement serves poorly. Where does it assume experience, time or resources they lack? Remove that assumption, try the new arrangement yourself and check that it still works for people previously well served.
```

<a id="m139"></a>

### 139　Passing the customer around

Do not make the customer repeat information. Use what they already gave you and finish what you can within your authority. If someone else must take over, write a handoff covering the open issue, attempts made, and desired outcome.

> After a transfer, the customer should not have to describe previous attempts a third time.

<a id="m140"></a>

### 140　An itinerary that crowds out the experience

Stop adding stops. Reserve uninterrupted time for what matters most, including travel, queues, and rest in the day’s budget. Pick the first stop to drop if delayed, then rebuild a day people can enjoy.

> If the first shop deserves an extra hour, what can we skip?

<a id="m141"></a>

### 141　A prototype that fails in production

Stop showcasing the best specimen. Find where the prototype relied on expert adjustments. Compare variation across batches, shifts, and materials. Improve the operation that affects yield most and assess the full batch again.

> An expert tuned the prototype by ear. Can the next shift reproduce the result?

<a id="m142"></a>

### 142　Solving the problem for the learner

Hold back the solution. Find my first mistaken choice, give just enough of a hint for the next step, and wait for my answer. Then change the setting and let me recognize the same principle unaided.

> Offer one clue and see whether the learner can find the next step.

<a id="m143"></a>

### 143　Work that fails at handoff

Stop reporting progress team by team. Have the next team use one real output without verbal explanations. Locate the first missing detail or disagreement in meaning, fix the handoff, and finish the joint task.

> A table lists quantities without units. The next team has to guess.

<a id="m144"></a>

### 144　An average that hides who lost out

Do not generalize an average improvement to everyone. Find who now struggles more and observe where they get stuck. Preserve the gains on the main path and make the task workable for the affected group.

> Self-service got faster but first-time visitors can no longer find the entrance.

[Negotiating a remedy when service falls short](prompts.md#p21) · [Use the deliverable](#m113) · [Understanding](#m147) · [Rare opportunities](#m172) · [Contents](#contents)

<a id="t25"></a>

## 25　Observation and understanding

**What never entered the decision?**

```text
Work back from the decision. Compare the material available then with the original now in hand. Find the lost qualifier, cropped detail or fact that was unknowable at the time. Reconsider the choice using what could have been known.
```

<a id="m145"></a>

### 145　Observation

Inspect originals before filtering, cropping, or aggregation. Act on a consequential detail lost in the summary.

> The transcript kept “yes” and lost “but Tuesday won't work.”

<a id="m146"></a>

### 146　Attention

Find the quiet detail that could invalidate the plan. Determine whether it binds before dropping other details.

> The exhibition opens at nine. Setup vehicles must arrive before eight.

<a id="m147"></a>

### 147　Understanding

The same material may serve opposing purposes. Identify what to preserve, change, explain, or experience. Clarify if the wrong choice could spoil the result.

> A family may want to keep the handwriting and folds on the back of an old photograph.

<a id="m148"></a>

### 148　Memory

Trace superseded decisions in time order. Propagate corrections to every affected part. Make the current state distinguishable from history.

> The delivery notice has the new address. Does the driver's route?

<a id="m149"></a>

### 149　Retrieval

Search beyond the current vocabulary by function, inverse operation, and older names. Favor records of actual attempts.

> When “cancel reservation” fails, look up releasing a place and admitting the next person on the waitlist.

<a id="m150"></a>

### 150　Abstraction

Find a common relation in two outwardly different successes. Test its scope on a similar-looking failure.

> Shift schedules and carpools both involve timing conflicts. Carpools also depend on location.

[Resume a drifting project](prompts.md#p2) · [Inspect actual inputs](#m92) · [Training-serving skew](#m95) · [Context selection](#m117) · [Contents](#contents)

<a id="t26"></a>

## 26　Construction and inference

**How can a new possibility become visible?**

```text
If a long list of candidates leaves you stuck, change what you search for. Describe incompatible combinations or construct a rule that generates a family of solutions. Use the hardest known case to see what work the new representation saves.
```

<a id="m151"></a>

### 151　Representation

Change a basic unit responsible for complexity. Solve the same hard case in both representations. Identify what got easier and what information was lost.

> For an exhibition shipment, replace the packing list with the pairs that cannot travel together.

<a id="m152"></a>

### 152　Inference

Separate necessity from sufficiency. Try a counterexample in each direction and correct the invalid implication.

> Passing the first round is necessary to win. Many who pass still lose.

<a id="m153"></a>

### 153　Causality

Would acting on this association change the outcome? Find another cause that fits the observation and an intervention that separates them.

> Experts tend to choose the new tool. Have the same people alternate tools on comparable tasks.

<a id="m154"></a>

### 154　Prediction

Before seeing new results, predict a range, its conditions, and where it may fail. Trace misses to the forecast or changed conditions.

> Predict how many rows will fill. Afterwards, examine the effects of rain and a second show.

<a id="m155"></a>

### 155　Imagination

Relax an inherited assumption and imagine a previously excluded design. Restore real constraints one at a time and keep what survives.

> If visitors cannot take the exhibit home, can they take measurements they made themselves?

<a id="m156"></a>

### 156　Invention

Name two conflicting requirements. Separate them in time, space, or level of detail and build a solution that preserves both.

> Keep the main argument visible. Let readers expand the lengthy calculation.

[Invent a better representation](prompts.md#p8) · [Invariants](#m11) · [Search over generators](#m83) · [Counterexample-driven testing](#m90) · [Contents](#contents)

<a id="t27"></a>

## 27　Taste and judgment

**What deserves to stay? What needs to change?**

```text
Find two excellent works that make opposite choices. Which risk did each creator take? Why was it worth taking there? Try the choice both ways on my material and keep the treatment that preserves its distinctive quality.
```

<a id="m157"></a>

### 157　Insight

Compare similar cases with opposite outcomes and dissimilar cases with the same outcome. Use both contrasts to isolate a testable explanation.

> Two talks on different subjects lose the audience on the same slide. How much must people remember there?

<a id="m158"></a>

### 158　Judgment

Judge the substance without names, brands, or my stated preference. Restore context that genuinely affects reliability or feasibility.

> Listen to the recordings blind. Then ask whether the venue can reproduce that sound.

<a id="m159"></a>

### 159　Taste

Compare two competent works. Choose the one worth keeping for a decade. Identify a restraint and a risk, then apply that choice to this draft.

> A chart labels only three anomalies. Readers can see the trend for themselves.

<a id="m160"></a>

### 160　Decision

Separate what must be settled today from what can wait for new information. Preserve valuable options that would otherwise disappear.

> Decide page size and binding before printing. Choose chapter order after a trial reading.

<a id="m161"></a>

### 161　Planning

Work backward from the deadline. Start the action whose earlier completion removes waiting for several others.

> The machine has a two-week wait. Use it to finish designing the specimens.

<a id="m162"></a>

### 162　Action

Observe what changed after acting. Distinguish acceptance from completion and follow through to the state the task requires.

> Open the export and check that the last pages made it into the file.

[Learn from excellent work](prompts.md#p4) · [Few-shot prompting](#m65) · [Independent ideation](#m80) · [Contents](#contents)

<a id="t28"></a>

## 28　Feedback and adaptation

**How can the next attempt improve?**

```text
Before acting, predict what should change if the judgment is right. Look again after the change. If the effect turns up elsewhere, find who inherited the work or paid the new cost. Use that finding in the next adjustment.
```

<a id="m163"></a>

### 163　Adaptation

Choose an observation with consequences for the next move. Obtain it and act accordingly. If every outcome leads to the same action, ask a better question.

> Listen from the back row before changing the actors' positions or pacing.

<a id="m164"></a>

### 164　Optimization

Put the improved step back into the full process. Follow the bottleneck as it moves. Compare more tuning with structural change.

> Faster picking left a queue at the packing station.

<a id="m165"></a>

### 165　Transfer

Transfer only a mechanism or constraint that genuinely matches. Test a condition the original field could assume but this one may lack.

> Traffic routing can inspire queue design. People with appointments may be unable to change lines.

<a id="m166"></a>

### 166　Communication

Describe shared facts, desired outcomes, and feared losses so each side recognizes its position. Propose a feasible trade.

> One party wants early delivery and another fears rework. Deliver the parts whose dimensions are settled.

<a id="m167"></a>

### 167　Coordination

State what each contributor owes whom. Have the receiver use one real output early, then expand parallel work.

> Send the longest subtitle first. Have the editor play it at actual speed.

<a id="m168"></a>

### 168　Reflection

Change the condition behind a recurring error. Try the change on a related but unfamiliar task before adopting it as a habit.

> After two missed attachments, check whether the model received their contents.

[Coordinate a project through delivery](prompts.md#p16) · [The Tail at Scale](#m40) · [Grounded execution](#m109) · [Prediction](#m154) · [Contents](#contents)

<a id="t29"></a>

## 29　Limits and new capabilities

**What would make something previously out of reach possible?**

```text
Find a threshold that would change how the result is used. Who could do what for the first time? Work backward to the operation that must disappear. Look at an exceptional success for clues to making that ability available on demand.
```

<a id="m169"></a>

### 169　Capability threshold

Work backward from the first point where real-time work, broad access, or continuous use becomes feasible. Let that threshold guide the effort.

> Fit an overnight calculation into one meeting and the team can revise the design on the spot.

<a id="m170"></a>

### 170　Work backward from scale

Work backward from tenfold, hundredfold, and ten-thousandfold targets. Which step must disappear at each scale? Find the first scale that forces a new principle.

> Loading alone takes two seconds against a tenth-second target. Try keeping data resident or updating only the changes.

<a id="m171"></a>

### 171　Avoid work

Identify results that can be inferred, shared, reused, or skipped before accelerating the remaining work. Preserve required accuracy.

> After a local edit, recompute only what depends on it.

<a id="m172"></a>

### 172　Rare opportunities

Examine rare consequential wins and losses hidden by averages. Find repeatable triggers and test whether you can induce or avoid them.

> The remotest branch is consistently faster. Which wait did it eliminate?

<a id="m173"></a>

### 173　Design for both

Locate the design choice that forces a trade-off. Make one cost conditional on need and check whether both outcomes can improve.

> Show a clear preview. Load full detail only where the user zooms in.

<a id="m174"></a>

### 174　Open a new use

Take an operation that has become cheap, accurate, or easy enough. Build a first use in a setting that could not afford it before.

> When an hour-long measurement takes a minute, can you follow the entire process?

[Look for a step change](prompts.md#p3) · [Value of Information](#m4) · [Amdahl’s Law](#m37) · [An overlooked discovery](#m134) · [Contents](#contents)

<a id="t30"></a>

## 30　Learning from exceptional work

**Which decision is worth borrowing?**

```text
Choose a work that solved a similar problem. Remove one specific choice in imagination. Which effect would disappear first? Recreate its cause in a form that suits my material and identify where the analogy breaks down.
```

<a id="m175"></a>

### 175　Sequence of ideas

Find the moment a fine lecture makes a concept necessary. Recreate that need in your material before introducing the definition.

> In The Feynman Lectures on Physics, trace how one concrete puzzle motivates the next step.

<a id="m176"></a>

### 176　Proof construction

Pause before a key construction. Try inventing it from the preceding constraints. Compare your attempt with the author's choice.

> Remove an auxiliary construction from a proof in What Is Mathematics? Where does the argument stall?

<a id="m177"></a>

### 177　Engineering choices

Inspect which complexity a strong design hides and which control it gives the user. Test that boundary on your hardest operation.

> Read The Design of Everyday Things and ask whether a newcomer can anticipate the result of an action.

<a id="m178"></a>

### 178　Dramatic tension

Find a fact a character knows but resists saying. Study how the reader notices it. Create a new scene with different relationships and stakes.

> In a play, who gains the upper hand when someone evades a question?

<a id="m179"></a>

### 179　Natural structures

Identify material, scale, and environmental conditions behind a natural phenomenon. Preserve the relevant relation and vary a condition to test the analogy.

> Before borrowing the branching pattern of a leaf, distinguish the jobs of transport and support.

<a id="m180"></a>

### 180　Learn from failure

Study a failure that made sense at the time. Reconstruct what was known and identify the changed condition that could justify a fresh attempt.

> Once heavy equipment comes apart into portable pieces, could one person use it in a new setting?

[Learn from excellent work](prompts.md#p4) · [Structure Mapping](#m8) · [Insight](#m157) · [Transfer](#m165) · [Contents](#contents)
