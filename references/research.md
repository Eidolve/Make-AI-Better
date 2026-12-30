# Research

For work whose aim is new knowledge in any field: a theory, a proof, a measurement, a method, a design principle, an interpretation. `methods.md` gives what makes a claim hold in each field. `data.md` covers numbers.

## What makes the question worth pursuing?

[Choosing a problem](../book/methods.md#t1) · [Derivations](../book/methods.md#t15) · [Research in progress](../book/methods.md#t9)

- Question: an important problem, and the reason existing approaches do not solve it.
- Insight: what you see that makes a new solution possible.
- Formulation: how the problem is represented: its variables, objects, model.
- Method: how the result is obtained: derivation, algorithm, experiment, computation, reading of sources.
- Result: what is found, or what becomes possible.
- Consequence: what it changes for the work that follows.

Residual networks, as an example. Question: why do deeper networks train worse? Insight: let each block learn the difference from its input, F(x) = H(x) - x. Formulation: blocks with a skip connection. Method: ordinary gradient training. Result: very deep networks train. Consequence: the skip connection becomes a standard part of later architectures.

The London cholera outbreak of 1854, as another. Question: how does cholera spread? Insight: if water carries it, deaths should cluster around a water source. Formulation: each death as a point on a street map that also shows the pumps. Method: counting deaths by nearest pump, and examining the households that did not fit. Result: one pump at the centre; the workhouse and the brewery, which had their own water, were spared. Consequence: an outbreak traced by where its cases are.

Strong work may be thin in some links. An ordinary question, insight, or result is not rescued by complexity elsewhere.

An idea opens a route. A principle says why the route should work. A theory says when it holds, what follows from it, and where it stops. Push from the first toward the third.

## Choosing the question

- If this were solved, what else would change?
- What is newly available (a result, a tool, data, a viewpoint) that makes it solvable now?
- Is the inherited formulation the right one? Its terms, variables, and measures of success were chosen by someone. Pose the problem again when a better form appears.

## Finding the structure

Before choosing a method, look for what makes the problem smaller:

- the variables that control the outcome, and the ones that do not matter;
- natural coordinates, scales, and dimensionless combinations;
- symmetries, invariants, conserved quantities;
- limits and extreme cases where the answer is known;
- the smallest instance that still contains the difficulty;
- a problem of the same structure in another field. Keep such a link only if it yields a new representation, derivation, prediction, or construction.

Then make it exact: an equation, a mapping, an optimisation problem, a probability statement, a logical claim, a definition precise enough to be wrong. Formalise to expose structure and to derive consequences. Symbols that do neither are decoration.

## Generating ideas

- Produce several before judging any, and make them differ in kind.
- Ways to get them: drop or invert an assumption; go to an extreme case; change the representation; carry over a method from a field with the same structure; ask what would make the problem easy, and whether that can be arranged.

## Where the next effort goes

Several steps are open at any point. For each, ask:

- What would change, in what is believed or in what is done next, for each way it can come out?
- How likely is it to come out in a way that changes something?
- What does it take: time, compute, an instrument, the person's attention?
- Does it open or close other routes?

Take the step that changes the most for what it takes. Do first the small step that could close a whole route. Early, spread effort over routes that differ in kind. Later, concentrate on the one that yields. Keep a share for a route that is unlikely to work and would change the kind of result if it did. Decide again after each result that changes the picture, by where the routes now stand and regardless of what has gone into them.

## Where the limit lies

An obstacle comes from one of four places: the problem itself, the representation, the method, or the present implementation. Find which. The boundary of the current approach is often taken for the boundary of the problem.

Work on the limitation that dominates. Ask whether a change of representation or assumption makes it disappear: an order of magnitude, a different complexity class, a capability that did not exist.

## Working

- Every computation, derivation, or experiment answers a stated question whose possible answers lead to different next steps.
- Study the quantity itself when you can, in preference to a stand-in for it.
- When two explanations fit what is seen, find the observation on which they differ and make it before building on either. An early wrong assumption decides which data are gathered for many steps after.
- When a result contradicts expectation, keep it in view. It may mean a wrong assumption, a missing variable, a failed approximation, a change of regime, or something new. Pursue it if it would change the picture. Leave it if it carries no information.
- After a result, ask which parts are accidental and which are stable, what can vary while the relation still holds, whether it is a special case of something more general, and what it predicts that nobody has looked at.

### Look for opportunities in the long tail

Study rare successes and costly failures separately. Choose a pair of close cases that the usual account struggles to explain. Do they straddle a threshold? Did the order of operations change? Predict the outcome of a third case and try it on fresh material. Preserve the unexplained results to guard against fitting a story to the same few cases.

## When progress stops

Compare the strongest result with the original problem. Work forward from what holds and backward from what would suffice. A missing lemma, an unobserved variable or a mismatch between a proxy and the intended quantity calls for different work. Supply that step. If the routes all pay the same cost, question the assumption that creates it.

Read the closest predecessor through the decisive construction. Put both in the same terms, try relabeling and specialization, and locate the first difference that changes a consequence. Never infer priority or duplication from an abstract.

Separate the repeatability of a finding, the adequacy of its explanation, practical usefulness and transfer. A failure in one leaves the others open. A reliable surprise may justify a better question. Derive a prediction that distinguishes it from the strongest alternative and make the observation. When choosing between routes, compare both on the same hard case with comparable resources.

## What counts as a contribution

It changes at least one of: what is understood, how uncertain an important thing is, which routes are feasible, what can be done, or the final result. State it as a claim with its support, in the form `methods.md` gives for the field.

## Judging the work

- Simple: few assumptions, nothing that could be removed.
- Unified: one relation covering what looked like separate cases.
- Natural: variables in which the statement is short.
- Surprising, then obvious: unexpected before it is understood, almost necessary after.
- Generative: it yields predictions, methods, and questions beyond the case in hand.

## Questions to keep asking

What is the most important question here, and am I working on it? What limits understanding or capability now? Which variables decide the result? Is there a better representation? Which assumption can be dropped? Do phenomena that look different share one structure? What does the best current explanation fail to explain? What does this result predict that has not been looked at? Is there a route that changes the kind of result?

## Do not

- Present tuned parameters, new names, taxonomies, combinations of existing modules, or common-sense lessons as contributions.
- Stop at the first explanation that fits.
- Keep refining a route that yields only small gains.
- Add structure the problem does not need, or special cases where one general method would do.
- Use a link to another field as decoration.
- State importance with adjectives. The theorem, the number, and the comparison show it.
- Present a conjecture as a result, or a numerical indication as a proof.
- Replace the research with process around it: plans, classifications, records of activity.
