# Comparing measurements that vary

How much a measured number such as a running time changes without a change to the code, how tools and studies compare an old and a new version, how reliable a simple rule is, what happens when many changes are tried, and which numbers hardly vary. What agents do with such numbers is in [agents/work-towards-a-measured-number.md](../agents/work-towards-a-measured-number.md). How a check allows for such changes is in [tooling/quality-limits-and-baselines.md](quality-limits-and-baselines.md).

## What the sources say

**How much a time varies**

- Quansight compared the same code with itself on GitHub Actions for 16 days. The ratio of the two times had a mean of 1.00 and a standard deviation of 0.05, but went from 0.51 to 1.36 (the results "after collecting data points for 16 days").
- In a study of 19 small benchmarks in 10 environments, nine of them in a cloud, the standard deviation was between 0.03% and 100.68% of the mean (Laaber and others, section 4.1).
- The guide of Criterion.rs shows examples of "improved" and "regressed" that came only from switching a laptop between battery and wall power.

**Old and new in turn, or one after the other**

- benchstat, the tool of the Go project, advises runs of the old and the new version in turn, and not first all of one and then all of the other.
- Chromium's Pinpoint runs both versions on the same device. It chooses at random which one goes first, and balances this.
- In Quansight's test, 4 of 108 comparisons of the same code looked like a change when the runs were interleaved, and 6 of 66 when they were not. With a single pass instead of two, it was 8 of 64 ("Summary of the strategies"). The source prints the second as 9.99%, but 6 of 66 is 9.1%.
- Laaber and others call running both versions on the same machines in random order a best practice (section 5.4.3).

**How many runs, and which rule**

- benchstat asks for at least 10 runs, and ideally 20. The number is chosen before the start. Running again until the result is significant is "a common statistical error".
- Lighthouse says that the median of five runs is twice as stable as one run, and gives no data for it.
- Two statistical rules differ in what they miss. With five machines and five trials on each, the rule that two confidence intervals must not overlap wrongly saw a change in 0.4% of the comparisons of the same code, and the Wilcoxon test in 0.6% (Laaber and others, section 5.3.2). With five machines, the first found slowdowns of 10% or less in 39% of the 190 setups, and the second in 79% (section 5.4.3).

**Many changes, and the one that looks best**

- Bing's team calculates that 30 tests of changes that do nothing, five at a time in six rounds, give more than a 50% chance of at least one significant gain. Among other things, it makes a last run, preferably a more sensitive one, that decides the result ("Replication Stage").
- In 1,026 experiments with users, each split into two halves, 168 were chosen because one half looked significant. That half overstated the effect, and more so in small experiments (Deng and others, Figure 1 and the text beside it).

**Gains that are too small to see**

- SQLite's developers say that a typical small improvement saves 0.1%, 0.05% or less, which cannot be measured as time, but that hundreds or thousands of them add up. They count with Cachegrind instead of a clock (sections 2.3 and 2.4).

**Numbers that hardly vary**

- benchstat names the size of a file as a unit that has no noise. One measurement of each version is then enough, and it warns if the values differ.
- Cachegrind's manual calls counts of instructions highly reproducible, and for some programs perfectly so. It still says that time is in general the better metric, because users notice it.
- SQLite's page says that Cachegrind repeats to seven or more digits, and a clock scarcely beyond one (section 2.3).

## What we observed

On 2026-12-30 we simulated the rule that [conventions/measured-goals.md](../../../conventions/measured-goals.md#what-counts-as-a-real-gain) uses: a gain counts if the medians differ by more than the farthest old value lies from the old median. Each value was drawn from a normal distribution, 40,000 times for each row. The gains are in standard deviations of a single run.

| Runs of each version | No difference, but counted as a gain | A gain of 1 found | A gain of 2 found | A gain of 3 found |
|---|---|---|---|---|
| 3 | 13.8% | 43.6% | 75.7% | 92.7% |
| 5 | 4.7% | 28.9% | 69.4% | 92.2% |
| 10 | 0.3% | 11.2% | 58.0% | 92.3% |

- **More runs make this rule stricter,** because the farthest value lies farther away. They do not make it find more.
- **With five runs, asking that every new run beats every old one** gave 0.4% false gains, but found only 37.5% of the gains of 2.
- **Counting every better median as a gain** was wrong in about half of the cases without a difference.
- **Of 20 changes that do nothing,** at least one passed the rule in 61% of 4,000 series with five runs each.
- **With noise that has a long tail to one side** (log-normal, with a sigma of 0.5), five runs gave 2.8% false gains.

This anyone can repeat with a few lines of Python. It says nothing about a computer that gets slower during the measurement, or about runs that depend on each other.

## Limits of the evidence

- We found no study that tests our rule, or the rule that every new run beats every old one, on real software.
- Quansight's comparisons on GitHub Actions are from one project, and the machines may have changed since.
- The numbers from Bing and from Deng and others are about experiments with users, not about the speed of code.
- We found no test of whether two builds of the same code always have the same size.

## Sources

Read on 2026-12-30 by a research subagent. The author agent compared each statement with the original text, and ran a simulation of its own.

- Variation: [Quansight on GitHub Actions](https://dev.to/quansightlabs/is-github-actions-suitable-for-running-benchmarks-111h), [Laaber and others](https://research.chalmers.se/publication/511491/file/511491_Fulltext.pdf) and [Criterion.rs](https://github.com/bheisler/criterion.rs/blob/3dbc6c618acb48885066422d81d50729aa17b2b7/book/src/user_guide/command_line_output.md)
- Tools: [benchstat](https://github.com/golang/perf/blob/331cfee220ce54d788076ce2dacde2fcfb53519a/cmd/benchstat/main.go), [Pinpoint](https://chromium.googlesource.com/chromium/src/+/449e3e4474e9382f230cbc925c0a7e7fbf25c111/docs/speed/perf_trybots.md) and [Lighthouse](https://github.com/GoogleChrome/lighthouse/blob/2eccdba47ae39bd37a572e573de67dd99cb6d915/docs/variability.md)
- Many changes: [Bing's experiments](https://www.exp-platform.com/Documents/2013%20controlledExperimentsAtScale.pdf) and [Deng and others](https://arxiv.org/pdf/1910.03788v2)
- Small gains and steady numbers: [SQLite](https://www.sqlite.org/cpu.html) and [Cachegrind](https://valgrind.org/docs/manual/cg-manual.html)

## Used by

- The rules for [a real gain](../../../conventions/measured-goals.md#what-counts-as-a-real-gain)
- A note for step 6.2 in [ROADMAP.md](../../../ROADMAP.md)
