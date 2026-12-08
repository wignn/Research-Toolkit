# Field families and risks
| Object | What to inspect | Risk |
|---|---|---|
| Complex Word field | begin/separate/end, instruction split over runs, result, nesting | unbalanced delimiters, dropped instruction |
| Simple field | `w:fldSimple` instruction and result subtree | flattening to visible text |
| Citation manager | actual observed add-in field/control/custom XML | incompatible metadata or deleted binding |
| Content control | `w:sdtPr`, ID/tag/lock/binding, sdtContent | binding loss or duplicate IDs |
| Bookmark | start/end ID/name and actual targets | REF/PAGEREF broken |
| TOC/SEQ/REF/PAGE | codes, result and switches, target, section | stale results, bad numbering |
| Comments/revisions | range markers, comment parts, ins/del/move and authors | orphaned metadata or lost review history |

Complex fields can span runs or paragraphs, nest and contain field results which look like ordinary text. Do not edit field ranges by regex or solely by visible strings. Field refresh and unlink are different operations. Updating cached displays is not the same as maintaining live citation metadata. Mendeley Cite and Zotero behavior must be verified in the installed versions; a `.bib` or RIS export helps source audits but does not recreate all live bindings.

Recovery: preserve originals; identify first revision where field/control disappeared; reapply approved prose-only changes to last valid copy; use native add-in to restore citations if authorized; recheck bibliography, cross-reference and render. Mark not verified if add-in unavailable. A digital signature invalidated by editing is not restored by copying signature imagery.
