# Four decisions for a small print studio

A fictional studio needs a wordmark that reads **FOLD** on an 18 mm label and a four-page public pitch for retail buyers. The examples below use proof notes, invented colours and a synthetic export. No project folder or account is required.

## 1. Which mark survives on the label?

Use [Logo Concept Reviewer](../../skills/logo-concept-reviewer/SKILL.md) with the following proof notes.

| Option | Supplied evidence | Decision |
| --- | --- | --- |
| A | The vertical stroke of the F doubles as the edge of a paper fold. Reads FOLD on white at 18 mm. | Advance for this use. Preserve the join. |
| B | A recoloured orange. No small proof. | Keep in A's family. Check colour separately. |
| C | A fold cuts through the O. Reads FOLD at 60 mm and FLD at 18 mm. | Reopen the O before reconsidering. |
| D | Missing preview. | Hold. |

A and C both use a fold. A uses the stem, C changes a counter. That distinction makes them different ideas. The notes support a provisional choice. They cannot establish what an unseen render looks like.

## 2. Can the accent carry the lettering?

Use [Brand Palette Studio](../../skills/brand-palette-studio/SKILL.md). Run from the repository root with a fresh output name.

    python skills/brand-palette-studio/scripts/palette.py skills/brand-palette-studio/assets/routes.json --target 4.5 --svg studies.svg

![Three role-based colour routes with text contrast measurements](colour-studies.svg)

The fictional brief requires 4.5 to 1 for the two text pairs. Harbour gives dark type on paper 13.52 to 1 and dark type on lime 10.05 to 1. Lime on paper yields only 1.35 to 1. Use lime as a field behind dark type. Keep it out of small text on paper. Compare the other two routes on the same board. The threshold is a project input.

## 3. What belongs in four pages?

Use [Portfolio Art Director](../../skills/portfolio-art-director/SKILL.md). Assume A and its credited label proof are cleared for this pitch. A shop photograph has no evidence of public use.

| Page | Job | Source and direction |
| --- | --- | --- |
| 1 | Recognise the studio | A on white with space around the whole word. |
| 2 | Understand the craft | Enlarge the F join beside a smaller complete mark. |
| 3 | Judge shelf-scale reading | Place the approved 18 mm proof with the supplied credit. Check at actual print size. |
| 4 | Invite a conversation | Close with the mark and a request for a printed sample. |

Hold the shop photograph. If retail context becomes mandatory, request an approved image or agree a labelled concept scene.

## 4. Does the PDF match?

Use [PDF Visual Preflight](../../skills/pdf-visual-preflight/SKILL.md). Run the sample tests with PyMuPDF available.

    python -B -m unittest discover -s tests -p test_creative_production.py -v

The synthetic three-page file stands in for a faulty four-page export. Its last page renders like the first, and a raster placement on page 2 measures 72 ppi against the example target of 180. Reconcile all four expected subjects before deciding which page to restore. The script cannot identify the absent subject or read a credit. The separate clean fixture checks that a matching file stays byte-for-byte unchanged.

The four skills also work independently. For approved export variants, use [Logo Delivery Preflight](../../skills/logo-delivery-preflight/SKILL.md). For an inventory and guide comparison, use [Brand Kit Consistency Auditor](../../skills/brand-kit-consistency-auditor/SKILL.md).
