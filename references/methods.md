# What makes a claim hold

A claim is as strong as what it rests on. This reference gives the standard of support in each kind of work, and the practice that meets it.

## Kinds of claim

Say which kind each claim is, at the place it is made.

- Derived or proved: state the assumptions.
- Computed: state the procedure, the inputs, and what the result was compared with.
- Measured or observed: state the conditions, the number of repeats, and the uncertainty.
- Reported by a source: cite it, with its date.
- Inferred: give the reasoning from the above.
- Conjectured: say what would follow if it is true, and which observation would settle it.

The first four kinds are established claims. In a record or a report, each claim carries its status: established, inferred, or guessed. The status survives every summary. A guess that loses its label in one summary is read as a fact in the next.

## By kind of work

| Work | A claim holds when | How it usually fails |
|---|---|---|
| Mathematics | every step follows from stated definitions and assumptions, and every case is covered | a case left out; a numerical indication offered as a proof |
| Theory and modelling | assumptions are stated, known limits are recovered, and it predicts something that could turn out otherwise | adjusted after the fact to fit; nothing it forbids |
| Experiment | the quantity itself was measured, with a control, under recorded conditions, often enough to know the spread | a setting read as a measurement; one run; no control |
| Computation and simulation | the result is stable under changes of resolution, step, and seed, and agrees with a case whose answer is known | unconverged; an error that happens to give a plausible number |
| Statistics and data | the sample, the comparison, and the spread are stated, and other explanations of the pattern were considered | selection; a common cause; many comparisons, one reported |
| Machine learning | the comparison is with a strong existing method on the same data and compute, over several seeds, with tuning data kept apart from the data for the final number | a weak comparison; tuned on the final data; one seed |
| Engineering design | the built thing meets the written requirement under the stated operating conditions, with margin, as measured | shown on one favourable case; the requirement never written |
| Life and medical science | controls, sample size, and assignment to groups are stated, and the effect is given with its size and interval | no control group; an effect reported without its size |
| Social science | how the data were collected and whom they represent is stated, and a causal claim says what rules out the other explanations | association read as cause; an unrepresentative sample |
| History and the humanities | each reading is tied to a source; who made the source, when, and why is weighed; sources that disagree are reported | a later account treated as first-hand; a passage quoted out of context |

## Experiments and measurements

- Before looking at results, write down what will be measured and what each possible outcome would mean.
- Change one thing at a time where possible. Keep a control that differs only in the thing studied.
- Repeat until the spread is known. A difference means something only relative to that spread.
- Record the conditions: settings, versions, date, instrument, sample.
- Know what each number is. A target is what was asked for, a setting is what was commanded, a measurement is what was observed. Only a measurement supports a claim about the world.
- Tie each reading to the action that produced it. A result left over from the previous setting, or from the previous version of the code, is a common false observation.
- Keep every run, including those that went against expectation.

## Computation

- Recover a case whose answer is known before trusting a new one.
- Vary resolution, step size, tolerance, and random seed, and report how much the result moves.
- Look at intermediate quantities, and plot before fitting.
- Compare with an estimate made by hand. A result far from the estimate needs an explanation before it is used.

## When explanations compete

List them. Work out where they predict differently. Make that observation first. Say which explanations remain.

## Reporting

- Enough that another person could repeat the work: what was done, on what, with which settings.
- Where the result holds, and where it was not tried.
- Results that went against the conclusion.
- What was not done.

## Integrity

- Report what was found, including what went against the hope.
- Give credit. Ideas, words, data, and code that came from others are attributed to them.
- Use data about people within what those people agreed to.

## Do not

- Report a setting or a target as a measurement.
- Draw a conclusion from one run where runs vary.
- Choose after the fact which runs, subsets, or measures to report.
- Adjust the way success is measured until the result passes.
- Present association as cause, or a fit as an explanation.
- Read part of an output and report on the whole.
- Present another's words, ideas, or data as your own.
- Write "proved", "confirmed", "significant", or "state of the art" without the object, the method, and the comparison beside it.
