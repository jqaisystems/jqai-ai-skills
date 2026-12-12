# Skill Quality Matrix

## Brand identity and creative production

[Worked brief and local checks](examples/brand-creative-production.md)

| Skill | Evidence | Limit |
| --- | --- | --- |
| [Logo Concept Reviewer](../skills/logo-concept-reviewer/SKILL.md) | Four proof notes | Relative judgement only |
| [Brand Palette Studio](../skills/brand-palette-studio/SKILL.md) | Three measured routes and SVG output | Opaque sRGB pairs only |
| [Portfolio Art Director](../skills/portfolio-art-director/SKILL.md) | Four-page plan with a held asset | Selection and sequence only |
| [Visual Revision Reviewer](../skills/visual-revision-reviewer/SKILL.md) | [Three fictional cards](examples/event-card-revision.md) | A preview can leave exact wording unverified |
| [PDF Visual Preflight](../skills/pdf-visual-preflight/SKILL.md) | Synthetic PDF checks | Needs visual review and an agreed specification |

**v0.20.0 scope:** [Client Delivery Auditor](../skills/client-delivery-auditor/SKILL.md) separates file completeness from evidence for each intended use. The [fictional media handoff](examples/embedded-music-handoff.md) compares two exports, their source track and whether either folder can be sent as-is.

**v0.19.0 scope:** [Video cut reviewer](../skills/video-cut-reviewer/SKILL.md) distinguishes a confirmed editorial discrepancy from missing evidence. Compare [the full-cut and grid-only findings](examples/video-cut-sample.md).

**v0.18.0 scope:** [Publication ledger](../skills/publication-ledger/SKILL.md) separates same-title works and keeps contradictory observations visible. The [fictional report](examples/publication-ledger-sample.md) demonstrates evidence classification, not live verification.

**v0.17.0 scope:** [Website change verifier](../skills/website-change-verifier/SKILL.md) records actual interaction outcomes. The [local two-page test](examples/responsive-website-verification.md) covers two widths and a fixture retest, not physical devices or live production.

v0.16.0 scope: 51 skills. See the [brand kit proof](examples/brand-kit-consistency-auditor-sample.md) for guide-to-handoff comparisons and the [release proof](examples/release-consistency-sample.md) for exact-release and historical-context checks. Both are evidence reviews, not approval to change the underlying material.

## Visual delivery preflight (v0.15.0)

| Component | Tested evidence | Limitation |
|---|---|---|
| [Logo delivery preflight](../skills/logo-delivery-preflight/SKILL.md) | Fictional missing, invisible, wrong-sized and structurally suspect variants | No automated visual, native or print approval |
| [GitHub safe publisher](../skills/github-safe-publisher/SKILL.md) | Fictional placed screenshots, changed bytes, skipped and recoverable states | Receipt matching does not inspect pixels or authenticate a reviewer |

## v0.14.0 candidate

| Component | Evidence | Boundary |
|---|---|---|
| [Static site handoff](../skills/static-site-handoff/SKILL.md) | Synthetic package, baseline, tampering, failure and link tests; [sample](examples/static-site-handoff-sample.md) | Local package verification is not live deployment proof. |
| [Article cover adapter](../skills/article-cover-adapter/SKILL.md) | Fictional wide/tall adaptations, source preservation, dimensions, margins and local visual review; [sample](examples/article-cover-adapter-sample.md) | Actual platform preview remains pending; fitting text is not a performance guarantee. |
| [Campaign proof tracker](../skills/social-campaign-proof-tracker/SKILL.md) | Fingerprint mutation, approval and conflicting-receipt tests; [sample](examples/social-campaign-proof-tracker-sample.md) | No external actions or consent authentication. |
| [Metadata verification](../skills/remove-ai-image-metadata/SKILL.md) | PNG/APNG, JPEG, WebP, GIF, decoder, preservation and refusal tests; [sample](examples/remove-ai-image-metadata-sample.md) | Supported default-cleaner pairs only; no new removal capability. |

## v0.13.0

| Component | Evidence | Boundary |
|---|---|---|
| [Backup readiness auditor](../skills/backup-readiness-auditor/SKILL.md) | Synthetic schema/decision tests and [fictional proof](examples/backup-readiness-auditor-sample.md) | Supplied evidence only; never authorizes destructive work. |
| Safety scanner | Redaction, baseline, read-error, and junction regressions | Reports stay private; detection is not a complete privacy guarantee. |
| Installers | Copy/receipt, conflict, dry-run, backup, rollback, and shell tests | No link repair or unmanaged replacement; Python 3.11+ required. |
| Setup guidance | Current official sources and reviewed synthetic setup cases | Discovery must be verified in the actual tool; no private installations changed. |

Use this matrix to compare the public skills by maturity, visible proof, safety sensitivity, and install notes. It is a practical adoption guide, not a certification. For the browsable examples index, use [`docs/examples/README.md`](examples/README.md). For the folder contract behind every skill, use [`docs/guides/skill-anatomy.md`](guides/skill-anatomy.md). For the complete first-install trust path, use [`docs/examples/first-install-proof.md`](examples/first-install-proof.md). For the post-release refresh path, use [`docs/examples/update-after-release-proof.md`](examples/update-after-release-proof.md). For smaller utility skill examples, use [`docs/examples/utility-skill-proof-pack.md`](examples/utility-skill-proof-pack.md). For responsive demo output proof, use [`docs/examples/demo-animation-v2-walkthrough-sample.md`](examples/demo-animation-v2-walkthrough-sample.md). For release-to-showcase handoff proof, use [`docs/examples/release-showcase-handoff-sample.md`](examples/release-showcase-handoff-sample.md).

## Matrix

| Skill | Category | Public maturity | Visible proof | Safety sensitivity | Safest install note |
|---|---|---|---|---|---|
| [`github-safe-publisher`](../skills/github-safe-publisher/SKILL.md) | Safety and publishing | Core first-install skill | First-run sample, fake-file review example, first-skill candidate pack, expected review, first install proof, and update-after-release proof | High | Recommended first install. Run it first on fake files, then review diffs before publishing. |
| [`case-study-writer`](../skills/case-study-writer/SKILL.md) | Public proof | Core public skill | Public-safe case study sample and workflow bundle coverage | High | Use fictional, generalized, or explicitly approved source material only. |
| [`release-announcement-writer`](../skills/release-announcement-writer/SKILL.md) | Public proof | Core public skill | Template reference, fake changelog sample, release announcement archive, release handoff proof, and demo launch bundle coverage | Medium | Pair with changelog facts and release checklist; avoid unsupported claims. |
| [`github-profile-proof-updater`](../skills/github-profile-proof-updater/SKILL.md) | Public proof | New public skill | Profile proof refresh sample, public proof index, catalog entry, and quick reference prompt | Medium | Fetch first, preserve README image paths, verify live GitHub rendering, and avoid local/private paths in proof notes. |
| [`social-campaign-proof-tracker`](../skills/social-campaign-proof-tracker/SKILL.md) | Public proof | New public skill | Social campaign tracker sample, public proof index, catalog entry, and quick reference prompt | Medium | Track only public links and human-reviewed replies; do not invent engagement or store private analytics exports. |
| [`research-brief-curator`](../skills/research-brief-curator/SKILL.md) | Content and research | Core public skill | Sample brief, sample items JSON, and content/research bundle coverage | Medium | Use public sources or approved notes; label anything that needs human review. |
| [`verify-public-claims`](../skills/verify-public-claims/SKILL.md) | Content and evidence | New public skill | Dedicated sample, claim-ledger template, evidence-status reference, independent forward test, catalog entry, and quick-reference prompt | High | Use current direct sources, preserve conflicts, and hold unsupported or stale claims before publication. |
| [`research-to-article`](../skills/research-to-article/SKILL.md) | Content and research | New public skill | Dedicated sample, article-package template, source-quality reference, independent forward test, catalog entry, and quick-reference prompt | High | Keep facts, analysis, and recommendations distinct; review every material citation and never treat the draft as published. |
| [`write-evidence-backed-profile`](../skills/write-evidence-backed-profile/SKILL.md) | Professional writing | New public skill | Dedicated sample, evidence-pack template, channel-output reference, independent forward test, catalog entry, and quick-reference prompt | High | Use approved evidence only, qualify adjacent experience, and omit unsupported credentials, relationships, metrics, or results. |
| [`outreach-pipeline-designer`](../skills/outreach-pipeline-designer/SKILL.md) | Growth and outreach | Core public skill | Reference workflow, scoring rubric, fake review-gated pipeline sample, and workflow bundle coverage | High | Keep prospect data, credentials, and sending actions outside the skill output. |
| [`etsy-listing-optimizer`](../skills/etsy-listing-optimizer/SKILL.md) | Growth and marketplace | Core public skill | Constraint reference, keyword workflow, batch notes, and fictional listing audit sample | Medium | Remove shop exports, private metrics, customer data, and live account details before use. |
| [`skill-reviewer`](../skills/skill-reviewer/SKILL.md) | Safety and review | Utility skill | Review checklist, sample `READY`/`REVIEW`/`BLOCK` decisions, catalog entry, and quick reference links | High | Use before installing third-party, downloaded, or modified skill folders. |
| [`web-scraper`](../skills/web-scraper/SKILL.md) | Content and extraction | Utility skill | Utility proof pack, catalog entry, workflow bundle coverage, and public-page usage notes | Medium | Use only on public or authorized pages and respect site rules. |
| [`remove-ai-image-metadata`](../skills/remove-ai-image-metadata/SKILL.md) | Media and provenance | New public skill | Dedicated public-safe sample, four-format functional verification, catalog entry, and quick-reference prompt | High | Inspect first, prefer verified copies, process only owned or authorized images, and never present metadata removal as proof that an image was not AI-generated. |
| [`em-dash-remover`](../skills/em-dash-remover/SKILL.md) | Content and copy | Utility skill | Utility proof pack, catalog entry, and common prompt examples | Low | Lightweight copy cleanup; preserve meaning and review edited copy. |
| [`code-deduplicator`](../skills/code-deduplicator/SKILL.md) | Development workflow | Utility skill | Utility proof pack, catalog entry, and common prompt examples | Medium | Review diffs carefully before applying code changes. |
| [`demo-animation-v2`](../skills/demo-animation-v2/SKILL.md) | Demo and presentation | Recommended demo skill | Responsive HTML template asset, rendered walkthrough sample, catalog entry, and demo launch bundle coverage | Low | Prefer this for new walkthrough demos; review the sample for pacing, captions, mobile controls, and safety checks. |
| [`demo-animation`](../skills/demo-animation/SKILL.md) | Demo and presentation | Legacy demo skill | Legacy engine reference and catalog entry | Low | Keep for older desktop-oriented demos; use v2 for new responsive demos. |
| [`php-form-mailer`](../skills/php-form-mailer/SKILL.md) | Development workflow | New public skill | Catalog entry and README prompt examples | Medium | Configure your own addresses via the ask-once config; test with a curl POST before going live. |
| [`client-intake-builder`](../skills/client-intake-builder/SKILL.md) | Development workflow | New public skill | Catalog entry and README prompt examples | Low | Review the generated form in a browser before sending it to a client. |
| [`cold-outreach-writer`](../skills/cold-outreach-writer/SKILL.md) | Growth and outreach | New public skill | Catalog entry and README prompt examples | High | Drafts only; a human reviews and sends every message from their own inbox. |
| [`lead-scorer`](../skills/lead-scorer/SKILL.md) | Growth and outreach | New public skill | Catalog entry and README prompt examples | High | Keep lead data local; write the rubric before scoring and audit reasons, not just numbers. |
| [`brand-voice-linter`](../skills/brand-voice-linter/SKILL.md) | Content and copy | New public skill | Catalog entry and README prompt examples | Low | Run report-only first; apply fixes after reviewing the suggested rewrites. |
| [`obsidian-daily-note`](../skills/obsidian-daily-note/SKILL.md) | Notes and productivity | New public skill | Catalog entry and README prompt examples | Low | Confirm the vault path on first run; the skill is append-only by rule. |
| [`idea-inbox`](../skills/idea-inbox/SKILL.md) | Notes and productivity | New public skill | Catalog entry and README prompt examples | Low | Point it at a dedicated ideas folder; it never edits or deletes existing ideas. |
| [`llms-txt-generator`](../skills/llms-txt-generator/SKILL.md) | Content and AI search | New public skill | Catalog entry and README prompt examples | Medium | Review the summary blockquote personally; it is the line AIs will quote. |
| [`vault-janitor`](../skills/vault-janitor/SKILL.md) | Development workflow | New public skill | Catalog entry and README prompt examples | High | Run the read-only scan first; approve specific groups and prefer the archive over hard deletion. |
| [`proposal-writer`](../skills/proposal-writer/SKILL.md) | Client work | New public skill | Catalog entry and README prompt examples | Medium | Save your real tiers in the ask-once pricing config first; review every proposal before it reaches a client. |
| [`follow-up-radar`](../skills/follow-up-radar/SKILL.md) | Growth and outreach | New public skill | Catalog entry and README prompt examples | High | Report first, drafts second; a human sends every message and confirms before any file is updated. |
| [`client-workspace-scaffolder`](../skills/client-workspace-scaffolder/SKILL.md) | Client work | New public skill | Catalog entry and README prompt examples | Low | Define the workspace template once; the skill never overwrites an existing client folder. |
| [`discovery-brief`](../skills/discovery-brief/SKILL.md) | Client work | New public skill | Catalog entry and README prompt examples | Low | Point it at existing material first so it only asks what is genuinely unknown. |
| [`implement-client-feedback`](../skills/implement-client-feedback/SKILL.md) | Client work | New public skill | Dedicated sample, reusable template, forward test, catalog entry, and quick reference prompt | Medium | Use the latest authoritative feedback, preserve keep and exclude decisions, and verify every implemented row. |
| [`client-delivery-auditor`](../skills/client-delivery-auditor/SKILL.md) | Client work | New public skill | Dedicated sample, reusable handoff template, synthetic package test, catalog entry, and quick reference prompt | High | Inspect files read-only first; the skill does not send, upload, deploy, or change permissions. |
| [`website-change-verifier`](../skills/website-change-verifier/SKILL.md) | Development workflow | New public skill | Dedicated sample, two verification references, localhost route test, portable script, catalog entry, and quick reference prompt | Medium | Test user-specified HTTP or HTTPS URLs and report only supported states; deployment is outside the skill. |
| [`skill-builder`](../skills/skill-builder/SKILL.md) | Agent workflow | New public skill | Catalog entry, README prompt examples, and the `_template` folder it builds on | Medium | Review the generated skill with `skill-reviewer` before installing it anywhere shared. |
| [`session-handoff`](../skills/session-handoff/SKILL.md) | Agent workflow | New public skill | Catalog entry and README prompt examples | Low | Facts only; verify the handoff reads cold and contains no secrets seen during the session. |
| [`agents-md-writer`](../skills/agents-md-writer/SKILL.md) | Agent workflow | New public skill | Catalog entry and README prompt examples | Low | Extend existing AGENTS.md/CLAUDE.md files; review the diff before accepting. |
| [`ops-status-report`](../skills/ops-status-report/SKILL.md) | Agent workflow | New public skill | Catalog entry and README prompt examples | Medium | Keep configured commands read-only; the report names problems, it never fixes them. |
| [`screen-recorder`](../skills/screen-recorder/SKILL.md) | Demo and presentation | New public skill | Catalog entry, README prompt examples, and the full reference script in the SKILL.md | Low | Windows only with FFmpeg on PATH; recordings capture whatever is on screen, so clear sensitive windows first. |

## Coverage Signals

### Added And Reconciled Inventory

| Skill | Maturity and visible proof | Safety boundary |
|---|---|---|
| [media-spec-checker](../skills/media-spec-checker/SKILL.md) | Tested utility; rules contract, synthetic image/video regressions, [sample](examples/media-spec-checker-sample.md) | Read-only local inputs; unknowns are unverified; no automatic dependency installs. |
| [automation-state-reconciler](../skills/automation-state-reconciler/SKILL.md) | Tested utility; versioned snapshots, receipt tests, [sample](examples/automation-state-reconciler-sample.md) | Offline comparison only; stale/incomplete evidence never permits removal. |
| [windows-reinstall-planner](../skills/windows-reinstall-planner/SKILL.md) | Tested utility; mocked collection and synthetic report tests, [sample](examples/windows-reinstall-planner-sample.md) | No real inventory in development; private metadata output, not proof of runnable applications. |
| [ai-image-run-pacing](../skills/ai-image-run-pacing/SKILL.md) | Existing August addition; instructions and catalog coverage | Provider limits must be rechecked; this release does not retest its workflow. |
| [local-app-public-demo](../skills/local-app-public-demo/SKILL.md) | Existing August addition; instructions and catalog coverage | Public demo sanitization requires separate review; implementation unchanged. |
| [thumbnail-set-designer](../skills/thumbnail-set-designer/SKILL.md) | Existing August addition; instructions and catalog coverage | Use approved reference material; implementation unchanged. |
| [thumbnail-legibility-check](../skills/thumbnail-legibility-check/SKILL.md) | Existing August addition; instructions and catalog coverage | Legibility judgments are not platform performance guarantees; implementation unchanged. |

The metadata upgrade adds selective XMP/Photoshop handling and preservation regressions. The article upgrade adds date provenance, credits, asset decisions, and an independent fictional forward test. See the [verification notes](examples/v0.12.0-verification.md).

### Library-Wide Signals

| Signal | Where to inspect it |
|---|---|
| First install path | [`docs/examples/first-install-proof.md`](examples/first-install-proof.md) |
| Update after release path | [`docs/examples/update-after-release-proof.md`](examples/update-after-release-proof.md) |
| First skill choice | [`docs/guides/first-skill-scorecard.md`](guides/first-skill-scorecard.md) |
| Fake first-run files | [`docs/examples/first-skill-candidate/README.md`](examples/first-skill-candidate/README.md) |
| Expected first review | [`docs/examples/first-skill-candidate/expected-review.md`](examples/first-skill-candidate/expected-review.md) |
| Public proof map | [`docs/examples/public-proof-index.md`](examples/public-proof-index.md) |
| Visitor routes | [`docs/examples/visitor-paths.md`](examples/visitor-paths.md) |
| Install verification | [`docs/guides/install-verification.md`](guides/install-verification.md) |
| Public-safe samples | [`docs/examples/README.md`](examples/README.md) |
| Utility proof pack | [`docs/examples/utility-skill-proof-pack.md`](examples/utility-skill-proof-pack.md) |
| Demo walkthrough sample | [`docs/examples/demo-animation-v2-walkthrough-sample.md`](examples/demo-animation-v2-walkthrough-sample.md) |
| Release showcase handoff | [`docs/examples/release-showcase-handoff-sample.md`](examples/release-showcase-handoff-sample.md) |
| Feedback implementation sample | [`docs/examples/implement-client-feedback-sample.md`](examples/implement-client-feedback-sample.md) |
| Client delivery audit sample | [`docs/examples/client-delivery-auditor-sample.md`](examples/client-delivery-auditor-sample.md) |
| Website change verification sample | [`docs/examples/website-change-verifier-sample.md`](examples/website-change-verifier-sample.md) |
| Public claim verification sample | [`docs/examples/verify-public-claims-sample.md`](examples/verify-public-claims-sample.md) |
| Research-to-article sample | [`docs/examples/research-to-article-sample.md`](examples/research-to-article-sample.md) |
| Evidence-backed profile sample | [`docs/examples/write-evidence-backed-profile-sample.md`](examples/write-evidence-backed-profile-sample.md) |
| Full catalog | [`docs/catalog.md`](catalog.md) |

## Reading The Columns

- Public maturity describes how ready the skill is for general public use.
- Visible proof describes the examples, references, or proof assets a visitor can inspect before installing.
- Safety sensitivity describes how careful a user should be with private inputs.
- Safest install note explains the safest first-use habit for the skill.

## Recommended Adoption Path

1. Start with [`github-safe-publisher`](../skills/github-safe-publisher/SKILL.md).
2. Follow the [`first install proof`](examples/first-install-proof.md) from clone to expected review.
3. Use the [`first-skill candidate pack`](examples/first-skill-candidate/README.md) so the first run uses fake files.
4. Compare your result with the [`expected first review`](examples/first-skill-candidate/expected-review.md).
5. Use the [`update after release proof`](examples/update-after-release-proof.md) when refreshing an installed skill after a new release.
6. Use [`TROUBLESHOOTING.md`](../TROUBLESHOOTING.md) if the skill does not appear after reload.
7. Use [`SECURITY.md`](../SECURITY.md) before working with sensitive or client-facing material.
8. Use [`docs/examples/workflow-bundles.md`](examples/workflow-bundles.md) when you want a multi-skill path.
9. Use [`docs/examples/release-showcase-handoff-sample.md`](examples/release-showcase-handoff-sample.md) when a release needs profile, website, upload package, and live verification alignment.
10. Use [`docs/guides/skill-anatomy.md`](guides/skill-anatomy.md) before adapting or creating a skill folder.

## Current Gaps To Watch

- Utility skills now have a shared fake-output proof pack. Future releases can split those into separate per-skill samples if the public library needs deeper proof.
- `demo-animation-v2` now has a public-safe walkthrough sample. Future releases can add a real rendered media artifact if the library needs visual proof beyond the sample page.
- Release handoff now has a public-safe sample. Future releases can add a shorter operator checklist if the handoff routine needs a compact daily-use version.

These are not blockers. They are the next places to improve if the public library needs more proof depth.
