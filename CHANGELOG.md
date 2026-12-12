# Changelog

Public release history for JQ AI Skills.

## v0.21.0 scope

Five new skills bring the catalog to 58. [Follow the print studio pitch](docs/examples/brand-creative-production.md) to compare logo ideas, measure colour pairs, plan a portfolio and check the exported PDF. [Review the event cards](docs/examples/event-card-revision.md) to see how Visual Revision Reviewer distinguishes a confirmed error from missing evidence.

The palette helper uses standard Python. PDF measurements require PyMuPDF. See the [release notes](docs/announcements/v0.21.0.md) for prerequisites and limits.

## v0.20.0 scope

[Client Delivery Auditor](skills/client-delivery-auditor/SKILL.md) now records separate decisions for a finished work and its standalone source assets. The [worked handoff](docs/examples/embedded-music-handoff.md) shows why one video can go to its recipient without the accompanying WAV. The library remains at 53 skills.

## v0.19.0 scope

Add [video-cut-reviewer](skills/video-cut-reviewer/SKILL.md) for editorial review of an existing export. Its [fictional example](docs/examples/video-cut-sample.md) shows which findings survive when only sampled frames are available.

## v0.18.0 scope

Add an offline [publication ledger](skills/publication-ledger/SKILL.md) for evidence tracking across projects, editions and destinations. See the [worked example](docs/examples/publication-ledger-sample.md).

## v0.17.0 scope

Record responsive checks per page, environment, viewport and interaction. See the [scope and fictional browser test](docs/announcements/v0.17.0.md). The library remains at 51 skills.

## v0.16.0 scope

Add brand-kit consistency auditing and a read-only post-release check. See the [scope and examples](docs/announcements/v0.16.0.md); use the GitHub Releases page for publication status.

## [v0.15.0](https://github.com/jqaisystems/jqai-ai-skills/releases/tag/v0.15.0)

Added logo delivery preflight and screenshot review for the exact public artifact. See the [fictional proof](docs/examples/visual-delivery-preflight.md).

## [v0.14.0](https://github.com/jqaisystems/jqai-ai-skills/releases/tag/v0.14.0)

Library at this tag: 49 skills.

- Add static-site-handoff for local hash-based packages, tamper checks and explicit upload-acknowledgement baselines.
- Add article-cover-adapter for faithful local derivatives with configurable target profiles and honest preview status.
- Extend social-campaign-proof-tracker with a read-only exact-package auditor and approval/receipt contracts.
- Add a separate read-only image-cleanup verifier without changing existing cleaner flags or removal boundaries.
- Add synthetic regressions, fictional proof samples and Linux/Windows CI coverage.

The social preview image is intentionally stable for 2026 and is not updated for every release.

## [v0.13.0](https://github.com/jqaisystems/jqai-ai-skills/releases/tag/v0.13.0) - 2026-10-14

Library: 47 skills. Publication is gated on passing CI for the exact release commit.

- Add backup-readiness-auditor: metadata-only evidence review with explicit incomplete, stale, and failed states.
- Withhold matched text in safety reports, protect linked baseline paths, scan baseline contents, and prevent blocking findings from being suppressed.
- Share a standard-library installer across PowerShell and Bash. Add dry-run preflight and explicit managed upgrades with retained backups; refuse unmanaged copies, local edits, links, and unsafe targets.
- Require Python 3.11+ for both installer entrypoints, without automatic dependency installation. Keep the legacy default destination for compatibility; document explicit current discovery targets.
- Refresh skill-builder and agents-md-writer guidance and add synthetic regressions, fictional proof, and release-manifest gates.

## [v0.12.0](https://github.com/jqaisystems/jqai-ai-skills/releases/tag/v0.12.0) - 2026-10-14

Library: 46 skills (43 previously on main plus three new utilities).

### Added

- `media-spec-checker`: read-only local image/video checks against versioned JSON rules, with explicit unverified results.
- `automation-state-reconciler`: offline snapshot and receipt comparison with a non-executing repair-plan template.
- `windows-reinstall-planner`: metadata-only PowerShell collection and private Python checklist/report generation.
- Fictional samples, synthetic regressions, mocked Windows collection, and CI test definitions.

### Improved

- `remove-ai-image-metadata`: selective XMP in JPEG, WebP, and PNG; parsed supported Photoshop slice text; preservation and malformed-input guards.
- `research-to-article`: distinct source/video/article dates, embed credits, permissions review, and visual-asset decisions.
- Catalog, quick reference, quality matrix, indexes, and bundles now include the four August additions already on main: `ai-image-run-pacing`, `local-app-public-demo`, `thumbnail-legibility-check`, and `thumbnail-set-designer`. Their implementations are unchanged.

### Release Gates

Publication is gated on explicit human approval and passing GitHub Actions for the release commit. See the release page for remote verification evidence. Generated operational data stays private.

## [v0.11.0](https://github.com/jqaisystems/jqai-ai-skills/releases/tag/v0.11.0) - 2026-07-14

Added three evidence-based writing skills, growing the library from 36 to 39 skills.

### Added

- Added `verify-public-claims` for claim-level evidence status, source dates, defensible rewrites, and unresolved checks.
- Added `research-to-article` for claim maps, metadata, finished articles, Link Maps, and publication-boundary reporting.
- Added `write-evidence-backed-profile` for evidence maps, audience-specific profile writing, qualifications, and omitted unsupported claims.
- Added one fictional public-safe proof sample for each new skill.
- Added an optional Evidence-Based Writing workflow bundle.

### Safety and verification

- Rewrote the workflows from general evidence-handling patterns instead of copying personal skill folders.
- Removed personal identity, local paths, client material, source registries, raw prompts, memory content, and user-specific voice rules.
- Passed official skill validation, independent synthetic forward tests, local link checks, and candidate safety scanning with zero findings.

## [v0.10.0](https://github.com/jqaisystems/jqai-ai-skills/releases/tag/v0.10.0) - 2026-07-14

Added three client-delivery and website-verification skills, growing the library from 33 to 36 skills.

### Added

- Added `implement-client-feedback` for traceable revision matrices, protected exclusions, controlled implementation, and item-by-item verification.
- Added `client-delivery-auditor` for promised-deliverable audits, package checks, generic handoffs, and unsent delivery messages.
- Added `website-change-verifier` for framework-neutral source, route, rendering, metadata, discovery, and deployment checks.
- Added one fictional public-safe sample for each new skill.
- Added a standard-library route checker with status, required-text, forbidden-text, timeout, and JSON interfaces.

### Safety and verification

- Rewrote the workflows from generalized patterns instead of copying private skill folders.
- Removed personal identity, local paths, client records, project codenames, account data, and private specialist-skill references.
- Passed official skill validation, synthetic forward tests, disposable localhost route tests, and public-safety scanning with zero candidate findings.

## [v0.9.1](https://github.com/jqaisystems/jqai-ai-skills/releases/tag/v0.9.1) - 2026-07-13

Added `remove-ai-image-metadata`, growing the library from 32 to 33 skills.

### Added

- Added a format-aware skill and standard-library Python helper for inspecting and removing explicit AI-generator or provenance metadata from PNG, JPEG, WebP, and GIF files without re-encoding picture data.
- Added copy-first defaults, encoded-payload verification, optional in-place backups, unsupported-format stop conditions, and responsible-use rules.
- Added a public-safe sample, catalog entry, quality-matrix row, quick-reference prompt, and v0.9.1 release announcement.

### Safety

- Strengthened the release checklist and pull-request template so new or changed skills require behavior review, candidate scanning, named-file diff review, and explicit approval before publication.

## [v0.9.0](https://github.com/jqaisystems/jqai-ai-skills/releases/tag/v0.9.0) - 2026-07-10

Added nine new skills, growing the library from 23 to 32, across two new categories: Client Work and Agent Workflow.

- Added `proposal-writer`: draft a client proposal from your own service tiers and terms; drafts only.
- Added `follow-up-radar`: find overdue outreach follow-ups in a folder of markdown and draft them, oldest first; report-first, never sends.
- Added `client-workspace-scaffolder`: scaffold a client project folder from a reusable structure template; never overwrites.
- Added `discovery-brief`: run a discovery interview and write the brief plus a strategy starter.
- Added `skill-builder`: author a new skill with the right storage tier, trigger-matching description, cross-workspace linking, and agent registration.
- Added `session-handoff`: freeze session state into a START_HERE.md for instant resume.
- Added `agents-md-writer`: generate the AGENTS.md plus CLAUDE.md contract that shares one skill set across Claude Code and Codex.
- Added `ops-status-report`: compile a workspace status snapshot ending in an Attention Needed section; read-only except the report file.
- Added `screen-recorder`: record a drag-selected region of the Windows desktop to a clean MP4 with FFmpeg; previously website-only, now in the repo.
- All business skills use ask-once configuration files instead of hardcoded personal data, and report or draft before acting.
- Updated the README with Client Work and Agent Workflow categories and nine prompt examples.
- Updated `docs/catalog.md` with At A Glance rows, detail sections, and two new bundles (Freelance Client Flow, Agent Workflow Setup).
- Updated `docs/skill-quality-matrix.md` with the nine new skills.
- Added a v0.9.0 release announcement.
- Kept the stable 2026 social preview unchanged.

## [v0.8.1](https://github.com/jqaisystems/jqai-ai-skills/releases/tag/v0.8.1) - 2026-06-13

Added two proof-workflow skills.

- Added `github-profile-proof-updater`: refresh GitHub profile visuals, preserve README image paths, verify live rendering, and document a proof trail.
- Added `social-campaign-proof-tracker`: plan LinkedIn/X proof campaigns, write platform-specific copy, add alt text, track published links, and prepare follow-up notes.
- Added public-safe samples for both proof-workflow skills.
- Kept `client-intake-triage` private because `client-intake-builder` and `lead-scorer` now cover adjacent public needs.
- Added a v0.8.1 release announcement.
- Kept the stable 2026 social preview unchanged.

## [v0.8.0](https://github.com/jqaisystems/jqai-ai-skills/releases/tag/v0.8.0) - 2026-06-11

Added nine new skills, growing the library from 12 to 21.

- Added `php-form-mailer`: wire any HTML form to a two-email PHP handler with no form SaaS.
- Added `client-intake-builder`: generate a branded single-file client intake questionnaire from four question banks.
- Added `cold-outreach-writer`: draft one personalised cold email with subject lines, LinkedIn note, and follow-up; drafts only.
- Added `lead-scorer`: rank a lead list into hot, warm, and cold tiers against a user-defined rubric.
- Added `brand-voice-linter`: lint copy against a voice guide for buzzwords, hedging, superlatives, and AI tells.
- Added `obsidian-daily-note`: append to today's Obsidian daily note from the terminal, append-only.
- Added `idea-inbox`: capture raw ideas as dated, tagged, indexed markdown files.
- Added `llms-txt-generator`: generate a spec-compliant llms.txt map of a website for AI assistants.
- Added `vault-janitor`: report-first folder junk scanner with sized groups and archive-first cleanup.
- All nine use ask-once configuration files instead of hardcoded personal data, and report or draft before acting.
- Updated the README with a Notes & Productivity category, nine prompt examples, and catalog rows for each skill.
- Updated `docs/catalog.md` and `docs/skill-quality-matrix.md` with the nine new skills.
- Added a v0.8.0 release announcement.
- Kept the stable 2026 social preview unchanged.

## [v0.7.5](https://github.com/jqaisystems/jqai-ai-skills/releases/tag/v0.7.5) - 2026-06-06

Added a release-to-showcase handoff proof sample.

- Added `docs/examples/release-showcase-handoff-sample.md` with a fictional Example Skill Library handoff path.
- Documented GitHub release, profile update, website source update, host upload package, live verification, cache-busted checks, and final `READY` status.
- Linked the sample from the README, start page, quick reference, examples index, visitor paths, public proof index, catalog, quality matrix, and changelog.
- Updated `docs/skill-quality-matrix.md` to `v0.7.5` with the new release handoff proof signal.
- Added a v0.7.5 release announcement.
- Kept the stable 2026 social preview unchanged.

## [v0.7.4](https://github.com/jqaisystems/jqai-ai-skills/releases/tag/v0.7.4) - 2026-06-05

Added a demo animation v2 walkthrough sample.

- Added `docs/examples/demo-animation-v2-walkthrough-sample.md` with a fictional Signal Desk walkthrough shape.
- Documented expected screens, captions, timeline, desktop/mobile review checks, and public-safety checks for generated demos.
- Linked the sample from the README, start page, quick reference, examples index, workflow bundles, public proof index, catalog, quality matrix, and changelog.
- Updated `docs/skill-quality-matrix.md` to `v0.7.4` with the new demo walkthrough proof signal.
- Added a v0.7.4 release announcement.
- Kept the stable 2026 social preview unchanged.

## [v0.7.3](https://github.com/jqaisystems/jqai-ai-skills/releases/tag/v0.7.3) - 2026-06-05

Added a utility skill proof pack.

- Added `docs/examples/utility-skill-proof-pack.md` with fake output shapes for `web-scraper`, `code-deduplicator`, and `em-dash-remover`.
- Linked the proof pack from the README, start page, quick reference, examples index, public proof index, catalog, quality matrix, and changelog.
- Updated `docs/skill-quality-matrix.md` to `v0.7.3` with the new utility proof coverage signal.
- Added a v0.7.3 release announcement.
- Kept the stable 2026 social preview unchanged.

## [v0.7.2](https://github.com/jqaisystems/jqai-ai-skills/releases/tag/v0.7.2) - 2026-06-04

Added an update-after-release proof trail.

- Added `docs/examples/update-after-release-proof.md` to connect pull, change review, temporary update test, selected reinstall, reload, and fake post-update check in one path.
- Linked the update proof from the README, start page, quick reference, examples index, public proof index, visitor paths, update guide, evaluation checklist, catalog, quality matrix, and changelog.
- Updated `docs/skill-quality-matrix.md` to `v0.7.2` with the new update proof coverage signal.
- Added a v0.7.2 release announcement.
- Kept the stable 2026 social preview unchanged.

## [v0.7.1](https://github.com/jqaisystems/jqai-ai-skills/releases/tag/v0.7.1) - 2026-06-03

Refreshed the skill quality matrix.

- Updated `docs/skill-quality-matrix.md` from `v0.5.3` to `v0.7.1`.
- Added current visible proof signals for first install proof, first-skill candidate pack, expected review, public proof index, visitor paths, install verification, examples, and catalog.
- Clarified maturity, safety sensitivity, and safest install notes for all public skills.
- Linked the refreshed matrix from the README, start page, quick reference, catalog, and changelog.
- Added a v0.7.1 release announcement.
- Kept the stable 2026 social preview unchanged.

## [v0.7.0](https://github.com/jqaisystems/jqai-ai-skills/releases/tag/v0.7.0) - 2026-06-03

Added a first install proof trail.

- Added `docs/examples/first-install-proof.md` to connect clone, first-skill choice, temporary install, folder verification, fake candidate run, and expected review comparison in one path.
- Linked the first install proof from the README, start page, quick reference, examples index, public proof index, visitor paths, catalog, and changelog.
- Added a v0.7.0 release announcement.
- Kept the stable 2026 social preview unchanged.

## [v0.6.9](https://github.com/jqaisystems/jqai-ai-skills/releases/tag/v0.6.9) - 2026-06-02

Added the expected first-skill candidate review.

- Added `docs/examples/first-skill-candidate/expected-review.md` with a concrete `READY` review output for the fake `Example Review Queue` candidate.
- Linked the expected review from the README, start page, quick reference, examples index, candidate pack, first skill walkthrough, first-run sample, public proof index, visitor paths, evaluation checklist, first skill scorecard, skill selection guide, catalog, and changelog.
- Added a v0.6.9 release announcement.
- Kept the stable 2026 social preview unchanged.

## [v0.6.8](https://github.com/jqaisystems/jqai-ai-skills/releases/tag/v0.6.8) - 2026-06-02

Added a first-skill candidate pack.

- Added `docs/examples/first-skill-candidate/` with a ready fake README, release note, and workflow summary for the first `github-safe-publisher` review.
- Linked the candidate pack from the README, start page, quick reference, examples index, first skill walkthrough, first-run sample, public proof index, visitor paths, evaluation checklist, first skill scorecard, skill selection guide, catalog, and changelog.
- Added a v0.6.8 release announcement.
- Kept the stable 2026 social preview unchanged.

## [v0.6.7](https://github.com/jqaisystems/jqai-ai-skills/releases/tag/v0.6.7) - 2026-06-02

Added a first skill walkthrough.

- Added `docs/examples/first-skill-walkthrough.md` to show the complete fake-data path after choosing `github-safe-publisher` as a safe first skill.
- Linked the walkthrough from the README, start page, quick reference, public proof index, visitor paths, examples index, evaluation checklist, first skill scorecard, skill selection guide, catalog, quick reference walkthrough, first-run sample, and changelog.
- Added a v0.6.7 release announcement.
- Kept the stable 2026 social preview unchanged.

## [v0.6.6](https://github.com/jqaisystems/jqai-ai-skills/releases/tag/v0.6.6) - 2026-06-02

Added a first-skill scorecard.

- Added `docs/guides/first-skill-scorecard.md` to help visitors score one safe, testable first install after evaluating the library.
- Linked the scorecard from the README, start page, quick reference, public proof index, visitor paths, examples index, evaluation checklist, skill selection guide, catalog, and changelog.
- Added a v0.6.6 release announcement.
- Kept the stable 2026 social preview unchanged.

## [v0.6.5](https://github.com/jqaisystems/jqai-ai-skills/releases/tag/v0.6.5) - 2026-06-01

Added a skill library evaluation checklist.

- Added `docs/guides/evaluate-skill-library.md` to help visitors review identity, license, install path, folder shape, safety boundaries, examples, release discipline, and first-skill choice before installing.
- Linked the checklist from the README, start page, quick reference, public proof index, visitor paths, catalog, and changelog.
- Added a v0.6.5 release announcement.
- Kept the stable 2026 social preview unchanged.

## [v0.6.4](https://github.com/jqaisystems/jqai-ai-skills/releases/tag/v0.6.4) - 2026-05-31

Added a public proof index.

- Added `docs/examples/public-proof-index.md` as a one-page map of install, safety, sample, system, and visual proof assets.
- Linked the proof index from the README, start page, quick reference, examples index, visitor paths, catalog, and changelog.
- Added a v0.6.4 release announcement.
- Kept the stable 2026 social preview unchanged.

## [v0.6.3](https://github.com/jqaisystems/jqai-ai-skills/releases/tag/v0.6.3) - 2026-05-31

Added an update guide for installed skills.

- Added `docs/guides/update-installed-skills.md` to show how to refresh one installed skill or a reviewed set of skills.
- Linked the guide from the README, start page, quick reference, install page, install FAQ, catalog, and visitor paths.
- Added a v0.6.3 release announcement.
- Kept the stable 2026 social preview unchanged.

## [v0.6.2](https://github.com/jqaisystems/jqai-ai-skills/releases/tag/v0.6.2) - 2026-05-31

Added a visitor paths page.

- Added `docs/examples/visitor-paths.md` to route visitors through evaluation, install, and public-proof publishing paths.
- Linked the visitor paths page from the README, start page, quick reference, examples index, and catalog.
- Added a v0.6.2 release announcement.
- Kept the stable 2026 social preview unchanged.

## [v0.6.1](https://github.com/jqaisystems/jqai-ai-skills/releases/tag/v0.6.1) - 2026-05-31

Added a quick reference walkthrough.

- Added `docs/examples/quick-reference-walkthrough.md` to show the path from clone to first safe prompt using `QUICK_REFERENCE.md`.
- Linked the walkthrough from the README, start page, quick reference, examples index, and catalog.
- Added a v0.6.1 release announcement.
- Kept the stable 2026 social preview unchanged.

## [v0.6.0](https://github.com/jqaisystems/jqai-ai-skills/releases/tag/v0.6.0) - 2026-05-31

Added a quick reference page.

- Added `QUICK_REFERENCE.md` as a short command and link map for first-use, install checks, common prompts, public-safe publishing checks, and visitor links.
- Linked the quick reference from the README, start page, install page, catalog, and release checklist.
- Added a v0.6.0 release announcement.
- Kept the stable 2026 social preview unchanged.

## [v0.5.9](https://github.com/jqaisystems/jqai-ai-skills/releases/tag/v0.5.9) - 2026-05-31

Added a skill install FAQ.

- Added `docs/guides/install-faq.md` to answer common first-install, install-all, target, reload, first-prompt, update, removal, and skill-review questions.
- Linked the FAQ from the README, start page, install page, one-minute install guide, install verification guide, troubleshooting guide, and catalog.
- Added a v0.5.9 release announcement.
- Kept the stable 2026 social preview unchanged.

## [v0.5.8](https://github.com/jqaisystems/jqai-ai-skills/releases/tag/v0.5.8) - 2026-05-31

Added an install smoke-test sample.

- Added `docs/examples/install-smoke-test-sample.md` to show a disposable temporary-target install check before real use.
- Linked the sample from the README, examples index, install verification guide, install page, start page, troubleshooting guide, and catalog.
- Added a v0.5.8 release announcement.
- Kept the stable 2026 social preview unchanged.

## [v0.5.7](https://github.com/jqaisystems/jqai-ai-skills/releases/tag/v0.5.7) - 2026-05-31

Added a skill reviewer sample.

- Added `docs/examples/skill-reviewer-sample.md` to show fictional `READY`, `REVIEW`, and `BLOCK` decisions before installing skill folders.
- Linked the sample from the README, examples index, catalog, skill review checklist, and `SECURITY.md`.
- Added a v0.5.7 release announcement.
- Kept the stable 2026 social preview unchanged.

## [v0.5.6](https://github.com/jqaisystems/jqai-ai-skills/releases/tag/v0.5.6) - 2026-05-31

Added a skill review checklist.

- Added `docs/guides/skill-review-checklist.md` to help review purpose, source, folder shape, permissions, scripts, metadata, sensitive material, test installs, and safe first prompts before installing a skill.
- Linked the checklist from the README, `START_HERE.md`, `INSTALL.md`, `SECURITY.md`, and catalog.
- Added a v0.5.6 release announcement.
- Kept the stable 2026 social preview unchanged.

## [v0.5.5](https://github.com/jqaisystems/jqai-ai-skills/releases/tag/v0.5.5) - 2026-05-30

Added an install verification guide.

- Added `docs/guides/install-verification.md` to confirm repo root, skill listing, temporary install target, copied folder, default install target, reload, and first prompt.
- Linked the verification guide from the README, `START_HERE.md`, `INSTALL.md`, `TROUBLESHOOTING.md`, and catalog.
- Added a v0.5.5 release announcement.
- Kept the stable 2026 social preview unchanged.

## [v0.5.4](https://github.com/jqaisystems/jqai-ai-skills/releases/tag/v0.5.4) - 2026-05-30

Added a public-safe skill request example.

- Added `docs/examples/skill-request-example.md` to show how to propose a new skill with fictional, public-safe material.
- Linked the example from the README, `CONTRIBUTING.md`, `SUPPORT.md`, `ROADMAP.md`, catalog, and examples index.
- Clarified that skill request and pull request examples should use fictional, public, or approved material.
- Added a v0.5.4 release announcement.
- Kept the stable 2026 social preview unchanged.

## [v0.5.3](https://github.com/jqaisystems/jqai-ai-skills/releases/tag/v0.5.3) - 2026-05-30

Added a skill anatomy guide.

- Added `docs/guides/skill-anatomy.md` to explain required files, optional support folders, metadata, install review checks, and creation checks.
- Linked the guide from the README, `START_HERE.md`, catalog, examples index, and skill quality matrix.
- Updated the skill quality matrix to `v0.5.3`.
- Added a v0.5.3 release announcement.
- Kept the stable 2026 social preview unchanged.

## [v0.5.2](https://github.com/jqaisystems/jqai-ai-skills/releases/tag/v0.5.2) - 2026-05-30

Added a public-safe examples index.

- Added `docs/examples/README.md` as the landing page for public-safe examples, workflow bundles, first-run samples, and sample data.
- Linked the examples index from the README, `START_HERE.md`, catalog, and skill quality matrix.
- Updated the skill quality matrix to `v0.5.2`.
- Added a v0.5.2 release announcement.
- Kept the stable 2026 social preview unchanged.

## [v0.5.1](https://github.com/jqaisystems/jqai-ai-skills/releases/tag/v0.5.1) - 2026-05-30

Added more fake-data examples for public skill evaluation.

- Added a `release-announcement-writer` sample that turns a fake changelog into release notes, website copy, and a compact post.
- Added an `outreach-pipeline-designer` sample for a human-reviewed outreach workflow with fake prospects and approval gates.
- Added an `etsy-listing-optimizer` sample for a fictional listing audit with title, tags, description, and review notes.
- Linked the new samples from the README and catalog.
- Updated the skill quality matrix to reflect the stronger example coverage.
- Added a v0.5.1 release announcement.
- Kept the stable 2026 social preview unchanged.

## [v0.5.0](https://github.com/jqaisystems/jqai-ai-skills/releases/tag/v0.5.0) - 2026-05-30

Added the adoption layer for visitors who want to evaluate, request, or contribute to the skill library.

- Added `ROADMAP.md` with the public-safe direction for near-term library work.
- Added `SUPPORT.md` with help paths, issue guidance, and sensitive-reporting boundaries.
- Added GitHub issue templates for skill requests, install or bug reports, and docs feedback.
- Added a pull request template with validation and public-safety checks.
- Added `docs/skill-quality-matrix.md` to summarize maturity, examples, safety sensitivity, and install notes.
- Added a v0.5.0 release announcement.
- Kept the stable 2026 social preview unchanged.

## [v0.4.5](https://github.com/jqaisystems/jqai-ai-skills/releases/tag/v0.4.5) - 2026-05-30

Added a root security and responsible-use policy.

- Added `SECURITY.md` with sensitive issue reporting, responsible-use rules, install safety, and public publishing boundaries.
- Linked the policy from `README.md` and `START_HERE.md`.
- Added a v0.4.5 release announcement.
- Kept the stable 2026 social preview unchanged.

## [v0.4.4](https://github.com/jqaisystems/jqai-ai-skills/releases/tag/v0.4.4) - 2026-05-30

Added a root release checklist so the public publishing routine is easier to inspect and repeat.

- Added `RELEASE_CHECKLIST.md` as the safe public release routine.
- Linked the checklist from `README.md` and `START_HERE.md`.
- Added a v0.4.4 release announcement.
- Kept the stable 2026 social preview unchanged.

## [v0.4.3](https://github.com/jqaisystems/jqai-ai-skills/releases/tag/v0.4.3) - 2026-05-30

Added a root changelog so visitors can understand the release history from the top level of the repo.

- Added this `CHANGELOG.md` file as the release-history index.
- Linked the changelog from `README.md` and `START_HERE.md`.
- Added a v0.4.3 release announcement.
- Kept the stable 2026 social preview unchanged.

## [v0.4.2](https://github.com/jqaisystems/jqai-ai-skills/releases/tag/v0.4.2) - 2026-05-30

Added a root troubleshooting guide for install and reload issues.

- Added `TROUBLESHOOTING.md`.
- Linked troubleshooting from the README, `START_HERE.md`, `INSTALL.md`, catalog, and one-minute install guide.
- Clarified common setup fixes for install target, reload, shell command, reinstall, and removal issues.

## [v0.4.1](https://github.com/jqaisystems/jqai-ai-skills/releases/tag/v0.4.1) - 2026-05-30

Added a root install command reference.

- Added `INSTALL.md`.
- Linked install instructions from the README, `START_HERE.md`, catalog, and one-minute install guide.
- Made the install path easier to find from the top level of the repo.

## [v0.4.0](https://github.com/jqaisystems/jqai-ai-skills/releases/tag/v0.4.0) - 2026-05-30

Added the top-level first-use route.

- Added `START_HERE.md`.
- Linked the start-here path from the README, complete catalog, and one-minute install guide.
- Clarified the visitor path from first overview to first useful skill run.

## [v0.3.9](https://github.com/jqaisystems/jqai-ai-skills/releases/tag/v0.3.9) - 2026-05-30

Added a first-run sample for `github-safe-publisher`.

- Added a fake-file safety review example.
- Showed the expected first-run output shape.
- Reinforced scanner summary and manual review gates.

## [v0.3.8](https://github.com/jqaisystems/jqai-ai-skills/releases/tag/v0.3.8) - 2026-05-30

Added a one-minute install guide.

- Gave visitors a short path to install one skill, reload their tool, and run a first prompt.
- Connected the install guide to the catalog and README.

## [v0.3.7](https://github.com/jqaisystems/jqai-ai-skills/releases/tag/v0.3.7) - 2026-05-30

Added workflow bundles.

- Documented practical multi-skill paths for public GitHub publishing, content and research, and demo launch work.
- Helped visitors choose a sequence instead of a single isolated skill.

## [v0.3.6](https://github.com/jqaisystems/jqai-ai-skills/releases/tag/v0.3.6) - 2026-05-29

Added the public catalog and stable 2026 preview alignment.

- Added the complete public catalog of installable skills.
- Aligned the public visual preview around the stable 2026 social asset.

## [v0.3.5](https://github.com/jqaisystems/jqai-ai-skills/releases/tag/v0.3.5) - 2026-05-29

Added a skill selection guide.

- Helped visitors choose the right first skill based on their job.
- Improved first-use navigation for the public repository.

## [v0.3.4](https://github.com/jqaisystems/jqai-ai-skills/releases/tag/v0.3.4) - 2026-05-29

Added a case-study sample release.

- Published a public-safe case study sample.
- Strengthened the repo as public proof for reusable AI workflow skills.

## Earlier Releases

Earlier v0.2.x to v0.3.3 releases established the first public skill folders, packaging structure, install scripts, validation workflow, launch assets, and announcement docs.

See [`docs/announcements/`](docs/announcements/) for the detailed release notes archive.
