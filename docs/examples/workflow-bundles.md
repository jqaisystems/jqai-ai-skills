# Workflow Bundles

## Brand identity and creative production

[Walk through the four decisions](brand-creative-production.md). Start with logo construction and letterforms. Test colour roles, sequence the portfolio and inspect the exported PDF. Keep artwork selection and publication permission separate.

## Protect the approved artwork

Use [Implement Client Feedback](../../skills/implement-client-feedback/SKILL.md) for requested changes. Before assembling a brochure, give [Visual Revision Reviewer](../../skills/visual-revision-reviewer/SKILL.md) the approved reference, revised still and change brief. Check the [revised credit](event-card-revision.md) independently of the date. Inspect the final export in [PDF Visual Preflight](../../skills/pdf-visual-preflight/SKILL.md) to catch new problems introduced by placement.

## Review an exported video

Use [media-spec-checker](../../skills/media-spec-checker/SKILL.md) for technical delivery rules and [video-cut-reviewer](../../skills/video-cut-reviewer/SKILL.md) for the shot list, wording, credits and sound. Record the two verdicts separately; neither is publication approval.

## Campaign evidence and publication history

Use [social-campaign-proof-tracker](../../skills/social-campaign-proof-tracker/SKILL.md) for one campaign package. For a cross-project view, map only relevant observations to exact inventory rows in [publication-ledger](../../skills/publication-ledger/SKILL.md). An approval record alone is not delivery evidence. Either skill works independently.

## Check the handoff, then the announcement

Use [brand-kit-consistency-auditor](../../skills/brand-kit-consistency-auditor/SKILL.md) when recipients need to know which asset to use. After publication, use the [post-release check](../../skills/release-announcement-writer/references/post-release-check.md) to verify what readers are told. Neither check requires the other.

## Visual delivery preflight

Check the approved logo variants with [logo-delivery-preflight](../../skills/logo-delivery-preflight/SKILL.md), then inspect any screenshots of the assets using [github-safe-publisher](../../skills/github-safe-publisher/SKILL.md). Either skill also works independently. [Fictional handoff](visual-delivery-preflight.md).

Use these bundles when one skill is useful, but the job naturally needs a small sequence of repeatable workflows.

Each bundle below is public-safe and uses generic examples. Adapt the prompts to your own workspace after reviewing what each skill does.

## Safe Publishing Handoffs

Use only the steps relevant to the requested output:

1. Adapt approved cover artwork with article-cover-adapter. Preserve the source, exact wording and visible credits.
2. Where metadata cleanup is requested, use remove-ai-image-metadata and its before/after verifier. Missing checks remain unverified.
3. For a static site, use static-site-handoff on the completed export. Separately authorize any upload; acknowledge only a complete exact-package upload.
4. For a campaign, use social-campaign-proof-tracker to freeze the package and compare approval/receipt evidence. Reconcile uncertainty before any retry.

Each skill works independently. This bundle does not authorize uploads, scheduling or publication. See the [static](static-site-handoff-sample.md), [cover](article-cover-adapter-sample.md), [campaign](social-campaign-proof-tracker-sample.md) and [metadata](remove-ai-image-metadata-sample.md) samples.

## Safe Recovery and Skill Maintenance

1. Use backup-readiness-auditor on an approved metadata evidence pack. Resolve missing checks without accessing application data.
2. Use skill-builder or agents-md-writer only for the requested authoring/setup task. Preserve shared links and private variants.
3. Use github-safe-publisher on the rewritten public candidate, review every finding, and maintain an exact private file manifest.

No step grants permission to restore, delete, install, commit, or publish as a side effect. See [safe installation](../guides/safe-installation.md) and the [fictional proof](safer-skills-recovery-sample.md).

## Bundle 1: Public GitHub Publishing

Use this bundle when you are turning private project work into public-safe GitHub proof.

### Install

```powershell
.\install.ps1 github-safe-publisher
.\install.ps1 case-study-writer
.\install.ps1 release-announcement-writer
```

### When To Use It

- You have a repo, README, example, release note, or case study that came from real project work.
- You want to publish the pattern without exposing source-only details.
- You need a release note, website blurb, or short launch post after the artifact is safe.

### Suggested Flow

1. Run `github-safe-publisher` on the candidate public artifact.
2. If the work needs a proof story, run `case-study-writer` from sanitized notes.
3. After the public artifact is ready, run `release-announcement-writer` from the final diff or changelog.

### Example Prompts

```text
Use $github-safe-publisher to review this README and docs folder before public release.
```

```text
Use $case-study-writer to turn this sanitized project summary into a public-safe case study.
```

```text
Use $release-announcement-writer to turn this changelog into GitHub release notes, a website blurb, and a short launch post.
```

### Expected Outputs

- Safety verdict with blocking issues, review notes, and ready state.
- Public-safe case study draft, if needed.
- Release notes and short launch copy.

### Review Gate

Do not publish until the safety review is `READY`, the diff is manually reviewed, and the final artifact contains only public-safe material.

## Bundle 2: Content And Research

Use this bundle when you collect public sources, extract page data, organize notes, and clean copy.

### Install

```powershell
.\install.ps1 research-brief-curator
.\install.ps1 web-scraper
.\install.ps1 em-dash-remover
```

### When To Use It

- You are collecting public links or saved notes into a daily or weekly brief.
- You need structured extraction from public or authorized pages.
- You want a final copy pass that removes one common AI-writing tell.

### Suggested Flow

1. Use `web-scraper` only when page extraction is authorized and useful.
2. Use `research-brief-curator` to turn approved links and notes into a brief with source tracking.
3. Use `em-dash-remover` on the final public copy if the style needs cleanup.

### Example Prompts

```text
Use $web-scraper to create a browser console script for this public paginated directory.
```

```text
Use $research-brief-curator to turn these public links into a weekly research brief with source labels.
```

```text
Use $em-dash-remover to clean this brief without changing the meaning.
```

### Expected Outputs

- Browser console extraction script, when needed.
- Source-aware brief with visibility labels.
- Cleaned final copy.

### Review Gate

Confirm source access is allowed, keep source links visible, and review the final brief before posting, sending, or archiving it publicly.

## Bundle 3: Demo And Launch

Use this bundle when you need to show a workflow and then announce it clearly.

### Install

```powershell
.\install.ps1 demo-animation-v2
.\install.ps1 release-announcement-writer
```

### When To Use It

- You have a tool, workflow, or system that benefits from a short visual walkthrough.
- You need a lightweight demo asset for GitHub, a website page, or a launch note.
- You want the release copy to match what the demo actually shows.

### Suggested Flow

1. Compare the target shape with [`demo-animation-v2-walkthrough-sample.md`](demo-animation-v2-walkthrough-sample.md).
2. Use `demo-animation-v2` to create the responsive walkthrough.
3. Review the demo for accuracy, readable text, and public-safe visuals.
4. Use `release-announcement-writer` from the final demo notes and shipped changes.

### Example Prompts

```text
Use $demo-animation-v2 to create a responsive walkthrough for this public workflow.
```

```text
Use $release-announcement-writer to write a GitHub release note and short launch post from this demo summary.
```

### Expected Outputs

- Responsive HTML walkthrough demo.
- Public-safe demo review notes.
- Release notes, website blurb, and short launch copy.
- Checklist of links or assets to verify before publishing.

### Review Gate

Check the demo at desktop and mobile sizes, confirm all on-screen text is public-safe, and verify that the launch copy only claims what the demo shows.

## Bundle 4: Client Revision And Delivery

Use this bundle when approved feedback must become a verified implementation and a reviewable final handoff.

### Install

```powershell
.\install.ps1 implement-client-feedback
.\install.ps1 website-change-verifier
.\install.ps1 client-delivery-auditor
```

### When To Use It

- You have revision notes that mix requested changes, things to preserve, exclusions, questions, and future ideas.
- You need evidence that implemented website changes work across source, build, routes, content, and browser behavior.
- You need to compare the final package with what was promised before preparing a handoff.

### Suggested Flow

1. Use `implement-client-feedback` to normalize the latest authoritative notes into a decision matrix.
2. Implement only confirmed in-scope changes and record evidence for each row.
3. Use `website-change-verifier` to test the supported source, build, route, content, and browser layers.
4. Use `client-delivery-auditor` to compare the package with the promised deliverables. A media review can verify a visible credit; it cannot authorize handing over the underlying asset. See the [embedded music handoff](embedded-music-handoff.md).
5. Review the generic handoff and unsent email draft before any external action.

### Example Prompts

```text
Use $implement-client-feedback to turn these revision notes into a traceable matrix, preserve literal decisions, and verify every implemented item.
```

```text
Use $website-change-verifier to verify this local website change across the source, build, routes, required content, forbidden content, and browser behavior.
```

```text
Use $client-delivery-auditor to compare this final package with the promised deliverables and draft a generic handoff plus an unsent email.
```

### Expected Outputs

- A feedback matrix with change, keep, remove, exclude, question, and future decisions.
- Verification evidence for every implemented row.
- A website verification report with explicit pass, fail, blocked, and not-run states.
- A delivery audit that separates complete, partial, missing, unverified, and awaiting-client items.
- A generic handoff and unsent email draft.

### Review Gate

Do not mark the work complete while any in-scope item lacks implementation evidence or verification. Do not send, upload, deploy, or change access permissions without separate human approval.

## Bundle 5: Evidence-Based Writing

Use this bundle when public writing must remain traceable to current evidence from first review through finished draft.

### Install

```powershell
.\install.ps1 verify-public-claims
.\install.ps1 research-to-article
.\install.ps1 write-evidence-backed-profile
```

### When To Use It

- Existing public copy contains factual, performance, attribution, or recency claims that need checking.
- A source set must become a finished article rather than a research brief.
- A bio, application, proposal introduction, or portfolio profile must use only approved evidence.

### Suggested Flow

1. Establish the audience, publication surface, evidence cutoff, and approved source set.
2. Use `verify-public-claims` to classify material statements and identify evidence gaps.
3. Use `research-to-article` when the result is a finished source-backed article package.
4. Use `write-evidence-backed-profile` when the result is audience-specific professional positioning.
5. Review held claims, source dates, links, qualifications, and omitted assertions before use.

Each skill also works independently. The article and profile skills do not require the claim-verification skill to be installed.

### Example Prompts

```text
Use $verify-public-claims to check this homepage copy against the supplied sources and rewrite anything unsupported or stale.
```

```text
Use $research-to-article to turn these current sources into a finished article package with a claim map and Link Map.
```

```text
Use $write-evidence-backed-profile to draft this application response from the approved evidence pack and omit unsupported claims.
```

### Expected Outputs

- A dated claim ledger with defensible replacement wording.
- A finished article package that separates fact, analysis, inference, scenario, and recommendation.
- Profile writing with an evidence map, qualifications, and omitted unsupported claims.
- A clear list of sources, conflicts, inaccessible evidence, and remaining checks.

### Review Gate

Do not publish a material claim that remains unsupported or stale. Do not hide source conflicts, invent access, submit forms, send messages, modify websites, or update public profiles.

## Local Verification And Recovery

These are optional combinations, not required dependencies:

- Media delivery: `thumbnail-set-designer` and `thumbnail-legibility-check` for concept review, then `media-spec-checker` for supplied technical constraints, then `client-delivery-auditor` for the package. `ai-image-run-pacing` is optional only when generation is authorized and current service limits are observed.
- Offline operations: `automation-state-reconciler` compares approved snapshots and receipts and prepares a repair plan. No connector, schedule, write, or deletion follows automatically.
- Recovery preparation: `windows-reinstall-planner` creates private inventory and checklist artifacts. Registration is not execution proof; reinstall decisions remain human-reviewed.
- Evidence-based writing: `research-to-article` keeps source/video dates, credits, and visual decisions separate from article publication/update dates. Embeds do not imply permission or publication approval.
- Public demonstration: `local-app-public-demo` may help showcase a local utility, after an independent public-safety review. Never include collected inventories or real snapshot exports.

Each skill remains independently usable.

## Choosing A Bundle

| If your goal is... | Start with |
|---|---|
| Publish proof from real project work | Public GitHub Publishing |
| Turn public sources into a brief | Content And Research |
| Show a workflow and launch it | Demo And Launch |
| Implement feedback and prove final delivery | Client Revision And Delivery |
| Check claims and create evidence-backed public writing | Evidence-Based Writing |

If you are not sure, start with one skill from [`docs/guides/skill-selection.md`](../guides/skill-selection.md) before installing a bundle.
