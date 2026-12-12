---
name: statistical-analysis
description: Use when selecting, checking, or reporting statistical analyses for research data, including assumptions, paired or independent comparisons, effect sizes, and confidence intervals.
---

# Statistical Analysis

Input: research question, design, data dictionary, raw or summarized data, and analysis plan. Output: justified analysis, assumptions, reproducible results, effect estimates, uncertainty, and limitations. See [decision guide](references/decision-guide.md) for design-sensitive choices.

1. Identify unit of analysis, outcome type, grouping/paired structure, sampling design, missingness, and pre-specified hypotheses before selecting a test.
2. Inspect distributions and design-specific assumptions. Use independent or paired procedures only when the observations warrant them. Consider robust/nonparametric alternatives when assumptions fail; explain trade-offs.
3. Report n, estimate, uncertainty interval, test/statistic and degrees of freedom where applicable, exact p-value, effect size, and multiplicity handling. Statistical significance does not establish practical importance or causality.
4. For small samples or violations, prioritize estimates and limitations. Do not silently remove outliers or change endpoints.
5. For reproducible descriptive summaries, run `python tools/research_toolkit.py summarize data.csv --group condition --metric outcome`. This tool does not perform inferential tests or evaluate assumptions.

Keep missing data visible, preserve original values, and report all analyses actually run. Never invent significance or manipulate findings to match a hypothesis.