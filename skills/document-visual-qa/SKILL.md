---
name: document-visual-qa
description: Render and visually inspect Word, PDF, PowerPoint and print-layout outputs before delivery.
  Use for layout verification, pagination, clipping, overlap, broken tables, missing glyphs, images, headers/footers,
  slide overflow, render-before-after and submission readiness. Distinguish actual visual inspection from
  structural or text-only checks and report renderer limitations.
---

# Document Visual QA

Act as a visual release gate, not a content author. Never claim an artifact was rendered or a page inspected when only text/metadata was checked.

1. Identify exact input/output version, expected paper/slide dimensions, renderer, available fonts and QA scope. If editing, render baseline and candidate using the same engine/settings. Do not overwrite an original or refresh external links/macros as part of rendering. Work locally unless authorized otherwise. Use [references/rendering.md](references/rendering.md) for renderer selection.
2. Export a disposable PDF or slide images using an available native renderer (prefer Word/PowerPoint on Windows for Office fidelity) or isolated LibreOffice profile; use a supported PDF rasterizer for every page. Record engine/version, page count, dimensions, and errors. Do not claim native Word fidelity from LibreOffice alone. Verify the render is of the current file, not stale output.
3. Inspect every page/slide for a full release check. Use contact sheets for navigation only; inspect at readable zoom, especially altered areas, neighboring pages, section transitions, footers, captions, equations and tables. Follow [references/visual-checklist.md](references/visual-checklist.md). Compare baseline/candidate by heading/content anchor rather than page number alone if pagination shifted.
4. Record issue ID, version, physical page/slide, printed label if relevant, location, severity, screenshot/description, repair and acceptance. Fix via the appropriate editing skill only when authorized. Re-render the latest file and repeat inspection, including dependent pages. Do not approve if clipping, corrupted objects, missing pages or unresolved important layout defects remain.
5. Report `PASS` (all claimed checks inspected), `FAIL`, `PARTIAL` or `NOT RUN` separately for rendering, visual inspection, content/structure and native-app verification. If tools unavailable, give a concrete manual QA procedure; do not replace visual checks with estimates. Deliver final requested artifact only; QA images are internal unless asked.
