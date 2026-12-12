# Statistical decision notes

Choose analysis from the design and estimand, not from whichever test produces a preferred p-value.

- Paired data: same participant/unit under two conditions or matched design. Analyze within-pair differences; report number of complete pairs and missing pairs.
- Independent groups: distinct sampling units with no pairing. Check group sizes, distributions, variance assumptions, and clustering before selecting a parametric or robust method.
- More than two groups or repeated measures: account for design and multiplicity; repeated observations are not independent.
- Binary, count, ordinal, time-to-event, clustered, or survey-weighted outcomes require methods suited to those scales/designs. Do not force them into a continuous-outcome t-test.
- Report estimates and confidence intervals alongside tests. For standardized effects, state the exact definition and small-sample correction if used.
- A non-significant result is not proof of no effect. Equivalence requires prespecified margins and an appropriate design.
- Check assumptions using design knowledge and diagnostics; a normality test alone does not determine whether inference is valid.

The bundled `summarize` command is descriptive only. Inferential analyses require a suitable reviewed tool or documented calculation; report versions, commands, and assumptions.