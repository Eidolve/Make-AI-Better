# How a method earns its place

[中文](judgment.zh-CN.md) · [30 questions, 180 methods](methods.md) · [Full prompts](prompts.md)

A teacher asks an assistant to comment on a proof. A student has written, “Each step improves on the last. Therefore we will reach our goal.” The assistant changes “therefore” to “it follows that.”

Try writing the errors as 1, 3/4, 5/8, 9/16, and so on, halving the distance to 1/2 each time. The error shrinks forever and never falls below 1/2.

A teacher preparing tomorrow's lesson could use those numbers to introduce limits. A student still working on the proof might need just one question. “How small does a decreasing error have to get?” A researcher designing an iterative method needs to find what in the update rule keeps the error from vanishing.

These are illustrative cases. The passages in block quotes are prompts to use with your own material.

## What deserves the effort?

### Hamming’s questions and opportunity cost

Suppose a model could predict a machine failure a day ahead with perfect accuracy. How many hours of downtime would the factory save?

One day might suffice if the spare part is on site. If delivery takes three days, a different set of questions opens up. Can we detect an earlier warning? Can several lines share a spare? A less precise signal that arrives earlier might be worth more than a perfect short-range forecast.

> Give the result to the person who must act on it. Follow their choices forward. Would greater accuracy, earlier notice or lower cost first enable a different action? Compare that opportunity with another hard problem we could tackle with the same effort. Choose a direction.

[Hamming’s questions](methods.md#m1) · [Value of information](methods.md#m4) · [Switching values](methods.md#m75)

### Equivalence and originality

A paper computes the ten largest values at the end of a stream. Our method offers them at any time. How much is hidden in “at any time”?

Read the proof. If the old method maintains the top ten after every arrival, the stronger result was implicit all along. Now allow deletions. Removing the leader can promote the former eleventh item. Keeping just ten values will no longer suffice. Here is a difficulty worth investigating.

> Read the decisive construction in the closest prior work. Express both approaches in the same terms. Try substitutions, rearrangements and special cases. Find the first difference that survives and an example that forces different decisions. Build on what already works and tackle the remaining difficulty.

[Reading prior work](prompts.md#p6) · [Equivalence](methods.md#m50)

### Looking for opportunities in the long tail

Most branches take two days to restock. The most remote branch consistently gets its order the next day. Its orders happen to close just before the truck leaves. Nearby shops miss the truck by half an hour. The longest journey has the shortest wait.

Perhaps that branch only carries staples. Compare orders for the same item at similar stock levels on either side of departure. Try an earlier cutoff at another branch. If waiting falls, do late customers now lose a day?

> Look for rare successes and unusually costly failures. For each, find the closest case with a different outcome. Identify a condition we can change and try to reproduce the effect elsewhere. Look beyond averages and check that the apparent regularity survives a new case.

[Long tails](methods.md#m172) · [Unexpected findings](methods.md#m134) · [People hidden by averages](methods.md#m144)

## Changing a constraint

### Work backward from a limit

A calculation takes 100 seconds. Solving takes 80 and preparation takes 20. Speeding up the solver tenfold brings the total to 28 seconds, a 3.57× improvement. Even an instantaneous solver would deliver at most 5×.

**Amdahl’s law** gives the general calculation. With workload and all other costs fixed, speeding up a fraction p of the original time by a factor k gives an overall speedup of $1/[(1-p)+p/k]$.

A 100× goal allows one second. Reading everything from scratch already exceeds that by 19 seconds. But what must we read the second time someone changes one setting on the same picture? Keep the unchanged parts and recompute only the affected regions. Redo the calculation for someone opening a new picture every time.

> Explore what it would take to reach 100×, 1,000× or even 10,000×. At which point must an entire class of work disappear? Change the representation, the algorithm or when the work happens. Measure first use, repeated use and a change of input separately. Include preparation, extra memory and final accuracy in the comparison.

[Amdahl’s law](methods.md#m37) · [Roofline model](methods.md#m38) · [Working backward](methods.md#m170)

### High cohesion, low coupling and deep modules

If the UI, command line and scheduler each select files, combine state and calculate offsets when an experiment resumes, changing the file layout means three edits.

Let the module that knows the storage layout make those decisions. The caller can ask to resume an experiment. But if a device received the last command and its acknowledgment was lost, the person deciding what to do next needs to know that the outcome is uncertain. Reporting failure could lead to a duplicate action.

> Identify the internal knowledge that every caller has to learn. Return those decisions to the module that does the work. Give callers a small interface with enough information to act correctly. Try two changes. If the implementation changes, who else must edit code? If an outcome changes, who needs to know?

[Cohesion and coupling](methods.md#m25) · [Information hiding](methods.md#m26) · [Deep modules](methods.md#m27) · [Idempotency](methods.md#m35)

### Structural identifiability

An exact area cannot tell you the length and width of a rectangle. Its perimeter lets you recover the two lengths but still leaves open which side faces east. Fitting a table through a door raises yet another question. Can you turn it?

When two mechanisms predict identical readings, ten thousand repetitions will leave them tied. Work out where their predictions diverge before buying another sensor or changing the experiment.

> Specify the quantity we need to identify. Construct two situations with identical observations that call for different actions. Find the extra observation that separates them, calculate the precision required and make the measurement.

[Identifiability](methods.md#m14) · [Strong inference](methods.md#m13) · [Conflicting results](prompts.md#v1)

### Teaching a system what an expert notices

Two shifts follow the same instructions but only the morning shift consistently meets specifications. Watch a cycle. The morning operator listens to the machine and waits for its sound to settle before feeding material. The manual says to wait three minutes.

Before making “listen to the machine” another fixed rule, ask what the operator hears. Compare sound, load and product quality. A more accessible measurement might tell the next shift the same thing.

> Watch a successful run. At each pause, glance back or adjustment, find out what the operator noticed and what choices were available. Give the system the observations and basic actions it needs to make those choices. Change the batch and see if it can handle a variation outside the script.

[Instruments](prompts.md#p9) · [Production](prompts.md#p14) · [Actual inputs](methods.md#m92)

## Recognizing good work

### What a line of dialogue leaves unsaid

“How long are you home for?” her mother asked.

“I got three days off.”

“I'll put the sheets out in the sun.”

“Mum, I booked a hotel.”

Move the last line to the beginning. Almost every fact survives. What disappears is the few seconds in which we could see the mother's plans taking shape. Borrow that timing from a play you admire. Change the relationship and decide afresh who learns the truth when.

> Choose a scene that handles a similar difficulty. Rewrite mine twice, moving only the moment of revelation. Who does the reader start worrying about? Which gesture takes on a second meaning? Keep the stronger version and cut the sentences that explain the characters' feelings for them.

[Dramatic tension](methods.md#m178) · [Distinct voices](methods.md#m137)

### What the reader needs to see together

A train is eighteen minutes late. Someone waiting at the station needs the new arrival time. A passenger wants to know if a connection is still possible. A dispatcher may need to know whether two trains now need the same track at once.

Sketch a single screen. Cover the headline and decorations. Can each reader find the two numbers that determine their next move? Keep those numbers together on a phone.

> Find the facts a reader needs to see at the same time. Put those side by side and reveal the rest on demand. Look at the result at its final size. Rearrange any comparison that forces the reader to hold one value in memory while hunting for the other.

[Charts](methods.md#m107) · [Recognition and recall](methods.md#m47) · [Reading order](prompts.md#p18)

### A useful mistake

Travel out at 30 km/h and back over the same distance at 60 km/h. Someone will say the average is 45. Let them choose a 60 km route and draw the distance travelled in each of the three hours. The slower speed occupies two of them.

Now spend an hour at each speed. This time 45 is exactly right. Together the two problems give a learner a chance to articulate the hidden assumption in their calculation.

> Find a nearby condition under which my answer would be right. Put both situations in front of me and wait for me to identify the difference. Once I can explain it, give me a case that looks entirely different and let me decide on my own.

[Concrete and abstract](methods.md#m97) · [Minimal hints](methods.md#m99) · [Transfer](methods.md#m102)

## When to change your mind

### Goal drift and independent judgment

“Maybe we could start with a report,” someone suggests at a meeting. Three retellings later the plan says “deliver a report.” The original question was which five orders were likely to be late tomorrow and who could reroute a truck today.

If dispatch closes at four, a beautiful report at five is too late. That one fact changes the order of work.

> Return to the original request. Where did a retelling turn a guess into a fact or a tactic into a requirement? Keep what is useful and supply the missing step. If I challenge your answer, recheck the point in dispute. Never change a factual judgment on the strength of my tone alone.

[Drift](methods.md#m121) · [Independent judgment](methods.md#m78) · [Handoffs](methods.md#m60)

### Goodhart’s law and real feedback

A service desk halves average handling time. How many calls does a customer now have to make to resolve one problem?

To try an AI support agent, give it two nearly identical conversations. In the first the customer has already tried a replacement card. In the second they only intend to. Then change a calm voice to an anxious one. How the agent listens can change. What the customer has already tried should stay the same.

> Find a way to score well while making the actual situation worse. Try it. Change one fact that should affect the decision and separately change an irrelevant detail. Watch what the system does next and follow the case through to resolution.

[Goodhart’s law](methods.md#m19) · [Service handoffs](methods.md#m139) · [Paired tasks](../evaluation/README.md)
