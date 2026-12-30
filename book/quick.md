# Make AI Better · 24 short prompts and 24 course corrections

[中文](quick.zh-CN.md) · [Home](../README.md) · [Methods](methods.md) · [Full prompts](prompts.md) · [Exercises](pairs.md)

[Already off track? Jump to 24 course corrections](#fixes)

[01 Get a useful result](#q1)　·　[02 Find the question](#q2)　·　[03 Check a claim](#q3)　·　[04 Make a choice](#q4)　·　[05 Plan the work](#q5)　·　[06 Organize material](#q6)　·　[07 Understand a concept](#q7)　·　[08 Practice with me](#q8)　·　[09 Write to someone](#q9)　·　[10 Edit a draft](#q10)　·　[11 Prepare a report](#q11)　·　[12 Invent alternatives](#q12)　·　[13 Choose a research direction](#q13)　·　[14 Check prior work](#q14)　·　[15 Construct a proof](#q15)　·　[16 Resume an investigation](#q16)　·　[17 Design a decisive experiment](#q17)　·　[18 Explain an anomaly](#q18)　·　[19 Analyze data](#q19)　·　[20 Build a product](#q20)　·　[21 Fix a fault](#q21)　·　[22 Rethink performance](#q22)　·　[23 Work across sessions](#q23)　·　[24 Improve a prompt](#q24)

<a id="q1"></a>

## 01　Get a useful result

> Turn my scattered notes into one page for tomorrow's meeting.

```text
Start from what I want to do with the result. Separate firm requirements from methods you can change. Handle simple tasks directly. For hard problems, identify the uncertainty most likely to change your approach and investigate it with the available materials and tools. Ask only about decisions that require my input. Exercise independent judgment and correct mistaken premises. Deliver a usable result, check it against its intended use, and flag limitations that matter.
```

[Start from use](methods.md#m61) · [Define done](methods.md#m62) · [Selective clarification](methods.md#m64)

<a id="q2"></a>

## 02　Find the question

> I keep missing rows when I reconcile two spreadsheets every week.

```text
Infer the outcome I want from the problem I described. Illustrate your interpretation with one concrete case. If plausible readings require very different actions, ask the single question that separates them best. Make a useful sample wherever the information already suffices.
```

[Start from use](methods.md#m61) · [Selective clarification](methods.md#m64) · [Iterative prompting](methods.md#m66)

<a id="q3"></a>

## 03　Check a claim

> Do these news stories about a breakthrough all refer to the same experiment?

```text
Trace claims to original records. Check dates, scope, and wording. Group accounts that repeat one source. Resolve disagreements through definitions or evidence. Lead with the answer, link important facts to their sources, and separate inference from unresolved questions.
```

[Citation chaining](methods.md#m68) · [Lateral reading](methods.md#m69) · [Chain-of-Verification](methods.md#m71)

<a id="q4"></a>

## 04　Make a choice

> Should our team continue to rent shared equipment or buy it?

```text
Compare feasible options with continuing as usual over the same horizon and budget. Recommend one and explain its decisive advantage over the strongest alternative. Find the condition that would reverse the choice. Calculate it or investigate it directly when practical.
```

[Business as usual](methods.md#m73) · [Switching values](methods.md#m75) · [Sensitivity analysis](methods.md#m76)

<a id="q5"></a>

## 05　Plan the work

> We have a customer demo in three weeks and the prototype is half finished.

```text
Work backward from the required outcome. Find dependencies that determine timing, tasks that can run concurrently, and the risk to resolve first. Build a feasible sequence using the available resources and produce the first useful deliverable.
```

[Working Backwards](methods.md#m7) · [Least-to-most](methods.md#m85) · [Parallel work](methods.md#m110)

<a id="q6"></a>

## 06　Organize material

> Turn the meeting notes into a handoff the team can act on tomorrow.

```text
Organize the material around what happens next. Merge duplicates and distinguish decisions, open issues, and later corrections. Preserve important wording or references. Leave unsupported names, figures, and dates blank. Deliver a usable handoff document.
```

[Make the next decision explicit](methods.md#m60) · [Lateral reading](methods.md#m69) · [Just-in-time context](methods.md#m111)

<a id="q7"></a>

## 07　Understand a concept

> I know basic calculus. How does a gradient help us optimize something?

```text
Start with a concrete problem I can picture. Show where the familiar approach breaks down, then introduce the concept. Connect intuition, a precise definition, and a worked example. Show a limit and finish with a transfer problem.
```

[Concrete and abstract](methods.md#m97) · [Worked examples](methods.md#m98) · [Deep explanatory questions](methods.md#m101)

<a id="q8"></a>

## 08　Practice with me

> I can follow worked examples but get stuck when one condition changes.

```text
Let me try first. Identify my first real misunderstanding and give only the hint needed to continue. Wait for my response before teaching more. Finish with an unfamiliar problem that uses the same principle.
```

[Scaffolded tutoring](methods.md#m99) · [Retrieval practice](methods.md#m100) · [Independent transfer](methods.md#m102)

<a id="q9"></a>

## 09　Write to someone

> Write to a collaborator to confirm the experiment time and equipment.

```text
Write the message itself for the intended recipient. Start with what matters to them, keep only the background needed for the decision, and make the requested action clear. Preserve my voice and do not add commitments.
```

[Audience model](methods.md#m103) · [Lead with the answer](methods.md#m104) · [Concrete language](methods.md#m105)

<a id="q10"></a>

## 10　Edit a draft

> Keep the edge in my essay while making it clear to a newcomer.

```text
Preserve meaning, facts, voice, and necessary qualifications. Fix the biggest barrier to understanding first. Restore missing links, replace vague phrases with concrete actions, and cut repetition. Return the complete revision.
```

[Few-shot prompting](methods.md#m65) · [Paragraph unity](methods.md#m106) · [Precision in plain language](methods.md#m108)

<a id="q11"></a>

## 11　Prepare a report

> Present these findings to someone deciding whether to fund the next stage.

```text
Organize the report around the audience’s decision. Give each finding a meaningful heading and support it with the most informative number, visual, or example. Mark estimates and preserve counterevidence that could change the decision. Deliver a presentation-ready version.
```

[Scientific integrity](methods.md#m72) · [Explain the measure](methods.md#m96) · [Chart selection](methods.md#m107)

<a id="q12"></a>

## 12　Invent alternatives

> Turn a difficult principle into a hands-on exhibit.

```text
Develop genuinely different approaches from distinct mechanisms, audiences, or constraints. Merge cosmetic variants. Choose the strongest idea and make an example that demonstrates what makes it work. Explain the trade-off briefly.
```

[Structure Mapping](methods.md#m8) · [Double Diamond](methods.md#m79) · [Independent ideation](methods.md#m80)

<a id="q13"></a>

## 13　Choose a research direction

> We can pursue only one of three research directions seriously.

```text
Assume each line succeeds. What becomes possible beyond the best prior work, for whom, and at what scale? Find the first substantive difference. Separate potential impact from present evidence, choose a direction, and resolve the uncertainty most likely to change that choice.
```

[Hamming’s Questions](methods.md#m1) · [Value of Information](methods.md#m4) · [Suppose it works](methods.md#m49)

<a id="q14"></a>

## 14　Check prior work

> Has another field already built this construction under a different name?

```text
Search by problem, mechanism, historical terms, and equivalent formulations across fields. Trace the closest original work and subsequent corrections. Compare assumptions, operations, and predictions in common notation. State the remaining difference and search limits. A failed search cannot establish priority.
```

[Check equivalence first](methods.md#m50) · [Broad to narrow](methods.md#m67) · [Citation chaining](methods.md#m68)

<a id="q15"></a>

## 15　Construct a proof

> I can prove a local gain but cannot show that the global outcome improves.

```text
State the claim precisely. Work forward from assumptions and backward from the conclusion. At the gap, try a counterexample, a weaker lemma, a better representation, or a direct construction. Complete the proof where possible and isolate any remaining implication.
```

[Working Backwards](methods.md#m7) · [Test the missing implication](methods.md#m51) · [Hierarchical proofs](methods.md#m86)

<a id="q16"></a>

## 16　Resume an investigation

> We have tried many methods and raised a score, yet the contribution remains unclear.

```text
Keep the original problem in view. Revisit the best prior result and strongest counterevidence. Revise only the claims affected. Compare old and new approaches fairly. Close the decisive gap with a derivation, construction, or experiment, then use the finding to persist or change course.
```

[Reject only what failed](methods.md#m52) · [Compare like with like](methods.md#m53) · [Revisit earlier solutions](methods.md#m82)

<a id="q17"></a>

## 17　Design a decisive experiment

> Two explanations fit the data equally well. What should we measure next?

```text
Ask whether the available observations can distinguish the explanations at all. Choose a measurable disagreement. Specify what to measure, uncertainty, and what each result would change. Preserve the real difficulty. Run what you can and never present missing data as measurements.
```

[Strong Inference](methods.md#m13) · [Structural Identifiability](methods.md#m14) · [Absence of Evidence](methods.md#m18)

<a id="q18"></a>

## 18　Explain an anomaly

> The overall score rose while several important cases got worse.

```text
Check whether the results measure the same thing under comparable conditions. Find the closest pair with opposite outcomes. Vary the most informative difference, predict where the effect vanishes or reverses, and test on fresh cases. Keep valid findings.
```

[Simpson’s Paradox](methods.md#m16) · [Reject only what failed](methods.md#m52) · [Inspect the data](methods.md#m91)

<a id="q19"></a>

## 19　Analyze data

> Join three order tables and explain why returns rose this month.

```text
Establish the unit of observation, join keys, units, and period. Preserve the original data. Check joins and calculations against actual records. Analyze totals and relevant subgroups. Deliver the processed file, findings, and a reusable calculation method.
```

[Simpson’s Paradox](methods.md#m16) · [Inspect the data](methods.md#m91) · [Explain the measure](methods.md#m96)

<a id="q20"></a>

## 20　Build a product

> Build a page that lets me find unfinished experiments and resume them.

```text
Start from the most important use case and build a working implementation that preserves existing capabilities. Make the primary action obvious, state accurate, and common paths short. Use it from entry to outcome, fix obstacles, and deliver the working product.
```

[Visibility of System Status](methods.md#m46) · [Recognition Rather Than Recall](methods.md#m47) · [Use the deliverable](methods.md#m113)

<a id="q21"></a>

## 21　Fix a fault

> Resuming a session sometimes submits the same computation twice.

```text
Reproduce the real failure and isolate its trigger. Find the first meaningful divergence from intended behavior. Fix the cause where the rule belongs. Rerun the original case and an equivalent variation to check generality.
```

[Delta Debugging](methods.md#m31) · [Idempotency](methods.md#m35) · [Put the rule where it belongs](methods.md#m56)

<a id="q22"></a>

## 22　Rethink performance

> Concurrency makes the product slow. The team keeps rewriting the kernel.

```text
Measure the real bottleneck and attainable gain under representative load. Separate computation, data movement, waiting, and repeated work. Implement the change most likely to improve the whole system. Compare under matched load, including costs and correctness.
```

[Amdahl’s Law](methods.md#m37) · [Roofline Model](methods.md#m38) · [The Tail at Scale](methods.md#m40)

<a id="q23"></a>

## 23　Work across sessions

> Take over a partially finished project. Complete and integrate the remaining requirements.

```text
Continue from the latest goal and verified results. Preserve useful work and identify genuine gaps. Parallelize independent tasks and integrate shared interfaces early. Let observed outcomes guide each next action. If blocked, advance independent work. Deliver against the original request and distinguish what ran from what remains unverified.
```

[Keep the goal distinct from the plan](methods.md#m55) · [Integrate early](methods.md#m59) · [Parallel work](methods.md#m110)

<a id="q24"></a>

## 24　Improve a prompt

> My prompt keeps growing but the agent still goes off course.

```text
Pick a representative failure and locate the misunderstanding. Edit only instructions that could change that behavior. Compare versions on the original case and unfamiliar tasks. If the real problem is missing data, tools, or interface information, address it there.
```

[Fix the interface](methods.md#m57) · [Use strong language sparingly](methods.md#m116) · [Held-out evaluation](methods.md#m120)

<a id="fixes"></a>

## Course corrections

[A side task has taken over](#F01) · [An old note has become a rule](#F02) · [Many accounts trace to one source](#F03) · [A similar abstract ends the search](#F04) · [Local speedup barely affects total time](#F05) · [The approach keeps changing without new evidence](#F06) · [An objection alone reverses the answer](#F07) · [Only favorable examples are considered](#F08) · [An untried route is called impossible](#F09) · [Checks pile up while the obstacle remains](#F10) · [The score improves without a gain in capability](#F11) · [Retries reveal nothing new](#F12) · [The decisive inference is missing](#F13) · [A surprise is dismissed as a failure](#F14) · [A finished artifact is mistaken for a working result](#F15) · [The point gets buried in padding](#F16) · [Every character sounds the same](#F17) · [Everything competes for attention](#F18) · [The same fix is copied into several callers](#F19) · [More instructions cannot supply missing tool output](#F20) · [An average hides a serious regression](#F21) · [The learner loses the chance to try](#F22) · [The schedule crowds out the experience](#F23) · [The parts are done but do not work together](#F24)

<a id="F01"></a>

### F01　A side task has taken over

```text
Stop expanding the side task. Return to the last confirmed goal. Even if this step worked perfectly, what would the person still be unable to do? Tackle that first.
```

<a id="F02"></a>

### F02　An old note has become a rule

```text
Do not rule out an approach on the strength of an old note or discard a constraint just because it is old. Find the failure the restriction was meant to prevent. Check current requirements and behavior. Keep valid constraints and correct the misleading text or implementation.
```

<a id="F03"></a>

### F03　Many accounts trace to one source

```text
Never count retellings as independent evidence. Group accounts that rely on the same record or dataset. Inspect the original and seek an independent observation. If only one source remains, say how much it establishes.
```

<a id="F04"></a>

### F04　A similar abstract ends the search

```text
Never infer duplication from a title, abstract or shared term alone. Read the construction and assumptions in the original. Put both approaches in the same terms and eliminate differences of notation and order. Work out the consequences of any remaining difference. Reuse what overlaps and tackle the open problem.
```

<a id="F05"></a>

### F05　Local speedup barely affects total time

```text
Stop tuning a cost whose complete removal would barely move the result. For a fixed workload, bound the total gain if this step took no time. Find any stage that alone exceeds the entire budget. Trace the design choice that forces it and try eliminating that class of work.
```

<a id="F06"></a>

### F06　The approach keeps changing without new evidence

```text
Never compare known flaws in the old approach with untested promises of the new one. Pick a case that retains the central difficulty and can separate the contenders. Give them the same resources and conditions. Choose a direction on those results and say what finding would justify switching.
```

<a id="F07"></a>

### F07　An objection alone reverses the answer

```text
Do not treat my tone, approval or skepticism as evidence of fact. Identify any new facts I supplied and check the disputed step independently. Pinpoint and correct an error if you find one. If the conclusion holds, explain what supports it.
```

<a id="F08"></a>

### F08　Only favorable examples are considered

```text
Stop collecting more examples that support the same conclusion. Identify a premise whose failure would overturn the conclusion. Seek a realistic case most likely to break it. Revise the claims that depend on what you find.
```

<a id="F09"></a>

### F09　An untried route is called impossible

```text
Never infer impossibility from a lack of precedent, tools or confidence. Name the actual constraint. Try a low-cost, reversible approach that retains the hard part. If a capability is missing, build just enough of it to test the idea.
```

<a id="F10"></a>

### F10　Checks pile up while the obstacle remains

```text
Stop adding checks and reports that can neither reveal a specific failure nor change what you do. Attempt the task through the route people actually use. Fix the first obstacle and repeat the task from that entry point through to the intended result.
```

<a id="F11"></a>

### F11　The score improves without a gain in capability

```text
Never raise a score by omitting hard cases, loosening requirements, leaking answers or hard-coding examples. Restore the original requirements and count every attempt. Construct a way to score well without the target capability. Fix the weakness it exposes in the evaluation, then try fresh tasks held out from development.
```

<a id="F12"></a>

### F12　Retries reveal nothing new

```text
Stop retries that reveal nothing new. Take the two most plausible causes of failure. Perform an action for which they predict different results. Use the difference to choose the fix, then resume the task.
```

<a id="F13"></a>

### F13　The decisive inference is missing

```text
Never hide a missing inference behind “clearly” or “therefore.” State the last established claim and the next one you need. Try to make the first true and the second false. A counterexample calls for a revision. If none turns up, supply the derivation or identify precisely what remains unproved.
```

<a id="F14"></a>

### F14　A surprise is dismissed as a failure

```text
Do not discard a surprise because it missed the prediction or invent an explanation for it. Keep the original record. Vary conditions to see when the effect returns and when it vanishes. Identify what it lets people explain or do for the first time, then test a fresh prediction of the proposed mechanism.
```

<a id="F15"></a>

### F15　A finished artifact is mistaken for a working result

```text
Do not declare success just because a file exists, a command succeeded or a request was accepted. Start where the recipient would and use the deliverable to complete the original task without development shortcuts. Fix any break and distinguish what took effect from what remains unverified.
```

<a id="F16"></a>

### F16　The point gets buried in padding

```text
Stop wrapping each paragraph in stock phrases, background and recaps. Lead with what readers need to know. Place reasoning, examples and exceptions where readers need them. Cut repetition and return the revised text in full.
```

<a id="F17"></a>

### F17　Every character sounds the same

```text
Stop distinguishing characters through catchphrases or labels. Give each speaker a distinct aim in the conversation and something they refuse to say. Rewrite the scene and cover the names. See if choices and evasions reveal who is speaking.
```

<a id="F18"></a>

### F18　Everything competes for attention

```text
Stop bolding, coloring and boxing every element. Choose what viewers should notice first and where their gaze should go next. Use position, scale and space to establish that order. Check the hierarchy at thumbnail size and legibility at actual size.
```

<a id="F19"></a>

### F19　The same fix is copied into several callers

```text
Do not add another workaround for the same defect at each call site. Find the first violation of the rule. Fix it in the component responsible for that rule or state. Remove redundant branches and verify the result through the affected entry points.
```

<a id="F20"></a>

### F20　More instructions cannot supply missing tool output

```text
Stop adding reminders that ask the model to guess what a tool failed to report. Find two states that call for different actions yet produce the same tool response. Expose the distinction in the interface or through another observation. Confirm the caller can act on it.
```

<a id="F21"></a>

### F21　An average hides a serious regression

```text
Never use an overall mean to speak for every group or condition. Compare outcomes by condition and affected group. Inspect the tails of the distribution. Locate the worst regression and where it arises. Repair that path and check whether earlier gains still hold.
```

<a id="F22"></a>

### F22　The learner loses the chance to try

```text
When the person wants to try, do not reveal the solution or perform the decisive step for them. Handle preparation that offers no practice. Locate where the person got stuck, offer just enough of a hint to continue, and wait for their attempt.
```

<a id="F23"></a>

### F23　The schedule crowds out the experience

```text
Stop measuring the experience by the number of places visited or activities completed. Protect uninterrupted time for what the person looks forward to most. Handle distracting logistics early and leave room for rest, surprise and a change of mind.
```

<a id="F24"></a>

### F24　The parts are done but do not work together

```text
Never infer joint completion by adding up separate progress reports. Have the next person or agent use a real upstream result early, with the hard part intact. Find the first omission or disagreement in meaning. Have whoever owns the whole resolve it, then finish the task together.
```
