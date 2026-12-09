# Engineering: code, systems, environments, infrastructure

The result is a thing that works under the conditions it will meet, and that people and agents can read, run, and change for years.

## Before changing anything

- Read the code involved, its callers, and the cases the project already has. The cases state which behaviours are intended, including some that look like faults.
- Learn how the project is built, run, and laid out, and follow its conventions for names, structure, and commits.
- Run it and watch what it does before forming a theory.
- See who else is working in the same area. Leave their files alone, put your suggestion where they will read it, and fetch before you commit.

## Cause, then change

- Make the problem occur again, and find where it begins.
- When several faults share a cause, change the shared layer once.
- Ask what kind of operation failed. A read that failed can be returned as failed. An operation that may already have written or sent something, and whose outcome is unknown, is reported as unknown. Reported as failed, it gets done twice. Reported as done, a loss is hidden.

## Design

- Choose the simplest design that handles the real cases. One mechanism, in one place.
- Each part has one responsibility and a clear boundary. Parts depend on each other as little as the work allows. State has one owner.
- A change fits the existing structure or replaces it cleanly.
- A general system stays general. Do not bend it to the task in hand, an example, or a benchmark.
- Published interfaces stay as they are unless changing them is the task.
- Remove and merge before adding. Something absent may have been taken out on purpose.

## Code

- Names, types, interfaces, and control flow carry the intent.
- Implementation code has no explanatory or narrative comments, no justification of a workaround, no stale instruction, and no commented-out code. Where a comment would explain why a poor design must stay, change the design.
- Keep licence notices, directives that tools require, documentation of public interfaces, and constraints imposed from outside that the code cannot express.
- Encode a real, recurring constraint in the narrowest place that enforces it: a type, an interface, a lint rule, a case. A fix for one place does not become a restriction on the whole system.

## Waiting, failure, long-running work

Every wait in a system satisfies five conditions.

1. It has an upper limit.
2. Its outcome, success or failure, is delivered exactly once, and the waiter is scheduled again.
3. A failure affects only the unit that was waiting on it.
4. When a parent ends, everything it started ends.
5. At any moment the system can say who is waiting on whom.

A time limit without cancellation leaves orphans that something else waits on forever. A retry has a count and ends in a reported result. Failures are of three kinds: outcome certain (return it), outcome unknown (say so), the runtime itself (stop and say so). Waiting is implemented in one place. The rest of the code returns results or raises failures of a named kind.

## Results of runs

- Make sure a result belongs to the run you think it does: this code, these settings, this data. A result left from the previous build is a common false observation.
- Know when an output was cut short. A conclusion from part of an output is about that part.
- Compare before and after in the same directory, on the same files, with the same data.

## Environments, infrastructure, performance

- One command brings it up from nothing, written where the next person looks first.
- Record the facts that took effort to find: ports, paths, build times, what already fails on the main branch, what the machine cannot do.
- Limits that matter (resources, permissions, isolation) are enforced by the system. A sentence in a prompt does not enforce them.
- Measure before optimising. Find where the time, memory, or bytes go, change the largest term, and give the number before and after.

## Finishing

- Run it end to end, in the form its user will meet.
- Run the cases for what you touched, and name the files.
- The change is finished when the stated behaviour is present and nothing else moved. Say what you ran and what you did not.
- One coherent change per commit, with a message that says what and why. Leave files, code, and data ordered so that the next person or agent can take over.

## Do not

- Patch where the symptom shows, add a special case, swallow an error in a fallback, or wrap a failing step in a retry.
- Lay a second implementation beside the first.
- Add what the task did not ask for: branches for cases that cannot occur, options nobody will set, an abstraction with one user, layers for backup and rollback, hashes and version stamps, repeated confirmation.
- Reach "passing" by editing the cases, loosening a comparison, or fitting one input.
- Stall at analysis, a plan, or a report when the change can be made.
- Undo something that looks wrong before learning whether it is intended.
