---
name: scientific-visualization
description: Use when designing, generating, or reviewing research figures and statistical charts for manuscripts, theses, or presentations.
---

# Scientific Visualization

Input: data or explicit summary values, audience, scientific question, output medium, and required format. Output: truthful figure specification, caption, and reproducible export instructions or code. For a category-summary plot, use `python skills/scientific-visualization/scripts/plot_csv.py data.csv --group condition --value mean --error ci --y-label 'Outcome (units)' --output figure.svg`; install Matplotlib separately in an isolated environment. See [export notes](references/export-notes.md) for SVG/PDF/PNG checks.

1. Match chart type to variable scales and comparison. Show distributions and uncertainty where meaningful; avoid visual encodings that exaggerate effects.
2. Preserve units, denominators, missingness, and sample sizes. Do not infer unavailable raw data from summary claims.
3. Choose legible colorblind-aware encodings, readable labels, explicit axes, and consistent scales. Avoid 3D and unnecessary decoration.
4. Include data source, transformations, statistical intervals, and limitations in caption or notes. Do not imply causality from correlation.
5. Export vector SVG/PDF when supported by the chosen renderer. PNG resolution is a renderer setting and must be stated, not assumed. Verify the output file opens and labels are not clipped.

Do not fabricate points, significance markers, or uncertainty. Report the software and code actually used; distinguish visual review from numerical validation.