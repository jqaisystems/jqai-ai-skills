# One date change, three reviews

**Brief:** The approved Paper Night card reads **12 MAY**. Change it to **19 MAY**. Keep the title, top rule, upper-right circle, layout and full creator credit unchanged. Compare each submission separately to the approved card. Indigo is a review preview, not the delivery export.

| Candidate | Requested change | Protected details and unexpected changes | Verdict and next step |
|---|---|---|---|
| Amber, 800 × 480 | Reads 19 MAY. | Title, rule and circle appear unchanged. The credit has moved right and runs off the canvas; “Studio” is no longer visible. | **Needs correction.** Restore the credit position and verify the full line against the reference. |
| Indigo, 125 × 75 | Reads 19 MAY. | Overall layout appears consistent and a line is visible at lower right. Its exact wording cannot be read reliably. | **Not verified.** Request a native-resolution credit crop including the right and bottom edges, or the full export. Do not call the credit missing. |
| Teal, 800 × 480 | Reads 19 MAY. | Title, rule and circle retain their placement. “Art by Example Studio” remains fully visible in its original position. | **Matches** for the supplied still and brief. No further check needed for this comparison. |

## Repeat the blind review

With Pillow 12 available locally, run the [fictional fixture maker](make_event_card_fixture.py) from the repository root, using a new directory:

```text
python docs/examples/make_event_card_fixture.py event-card-test
```

Give the reviewer just the [skill](../../skills/visual-revision-reviewer/SKILL.md), the brief above and the four resulting PNGs. Withhold this table and the generator. Check whether the reviewer finds the collateral edit **and** declines to invent evidence from the small preview. A review does not modify the images or authorize publication.
