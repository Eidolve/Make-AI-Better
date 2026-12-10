# Experiments on real systems

For work on instruments, benches, samples, running systems, and field measurements, including experiments that a person carries out on your instruction. Results come back slowly, actions can damage equipment or samples, the system drifts while it is measured, and the operator's time is scarce. `long-work.md` covers the ordering of slow runs and the use of shared equipment.

## Before touching anything

- Learn the limits of the equipment: maximum power, voltage, temperature, speed, and what must never be done.
- Learn its present state: what is connected, what is set, when it was last calibrated.
- Write the sequence down before running it. Rehearse it in simulation or at the safest setting.

## Design

- The question, the quantity to be measured, and what each possible outcome would mean.
- A reference measurement of something known, and a control that differs only in the thing studied.
- The range, the step, and the number of repeats.
- The order of the measurements, interleaved or randomised so that drift is not taken for the effect.
- An estimate of the expected value, made beforehand.

When each trial takes hours, choose the trial whose outcome separates the explanations still standing.

## Reference first

Measure the known thing at the start of every session, and again whenever a result surprises. If the output power falls, measure the input power before adjusting the coupling. Many apparent effects are a change in the reference.

## During the measurement

- Record raw readings and conditions: settings, time, temperature, sample, state of the instrument.
- Change one thing at a time.
- Let the system settle after each change before reading.
- Look at the first few points before committing to a long scan.
- When a reading falls outside the expected range, stop and find out why.

## Readings

A setting is what was commanded. A reading is what was observed. Each reading belongs to one setting and one moment. A reading left from the previous setting is a common false observation.

## Instructions to a human operator

The operator does what the instruction says, so it has to be complete and exact.

- One action per line, in order.
- What to set, to what value, with the unit.
- What to read, from which instrument, and how to record it.
- What to do if a named thing happens, and what must not be done.
- Ask for the raw reading. Interpretation comes after.
- Afterwards, ask what was actually done, including anything that differed from the instruction.

An example:

1. Set the source to 1.10 GHz and -10 dBm. Never go above 0 dBm: the amplifier input is rated to +5 dBm.
2. With the sample bypassed, read the power meter and write down the value in dBm. This is the reference.
3. Insert the sample, wait 30 s, read the power meter, and write down the value.
4. Do steps 2 and 3 three times, alternating.
5. If a reference reading differs from the first by more than 0.2 dB, stop and send me the readings.

## After

- Compare the result with the estimate made beforehand.
- Look at the raw data before the processed data.
- Keep every run, including the failed ones, with the reason for the failure.
- Note what the next session should do differently.

## Do not

- Change several things at once.
- Skip the reference measurement.
- Exceed a limit to see what happens.
- Run a long scan without looking at its first points.
- Smooth or drop an anomaly before understanding it.
- Report a setting as a reading.
- Give an operator an instruction that leaves a choice open.
- Discard raw data.
