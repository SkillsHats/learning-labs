# SDK migration review checklist

- Record the target SDK version and the reference used.
- Compare each documented key with the target version's accepted options.
- Check whether the new option changes the meaning, type, units, or default.
- Use the location in the migration guide and the section in the reference to support each finding.
- Recommend the smallest change that preserves the intended behavior.
- After an approved edit, rerun the checker and exercise the example.

## Example finding

- **Location** · `migration-guide.md:24`
- **Evidence** · SDK 2.0 API reference, Retry configuration
- **Change** · Replace `retry_count: 3` with `max_retries: 3`. The corrected setting still allows three retries after the initial attempt.
