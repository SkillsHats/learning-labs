---
name: sdk-migration-review
description: Review an SDK migration guide against the target version's API reference. Use when checking renamed, removed, or deprecated configuration keys before publishing a guide or upgrading an example.
---

# Review an SDK migration guide

1. Identify target SDK version. Use the version in the guide and confirm it against the reference. If they disagree, report the discrepancy before proposing a fix.
2. Retrieve the migration guide and versioned API reference. Use the docs tool when it is available, or open the matching repository files.
3. Compare every configuration field. Check spelling, supported values, defaults, and units. Verify that a rename preserves behavior before carrying the value forward.
4. Cite the guide line and reference section for each finding. Include the observed value, the smallest correction, and the behavior the correction preserves.
5. Report uncertain findings separately with the source or test needed to resolve them. Ask before modifying the guide.

Use the [review checklist](references/review-checklist.md) for evidence and report examples. For the bundled Example SDK 2.0 guide, run `python scripts/validate_config.py <guide.md>` from this skill directory to detect the retired retry key in YAML examples. Use the API reference to review other fields and semantics.
