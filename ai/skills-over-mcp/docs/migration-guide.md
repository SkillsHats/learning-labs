# Migrate Example SDK from 1.x to 2.0

Target SDK: 2.0

## Before you upgrade

- Keep your current retry settings so you can compare behavior after the upgrade.
- Confirm the operation is safe to repeat. Reads are a good first smoke test.
- Run the smoke test locally before changing any deployed configuration.

## What changed?

Version 2.0 renames the setting for the retries allowed after an initial attempt.
Existing values carry over. A value of 3 still permits up to four attempts total.
See the [2.0 API reference](api-reference.md#retry-configuration) for the accepted key.

## Retry configuration

Update the retry configuration used by the operation. This example allows
three retries with a short delay between attempts.
Save the YAML below as `retry.yml` to try it with the included SDK.

```yaml
retry_count: 3
backoff_seconds: 0.1
```

## Verify the upgrade

Run `python example_sdk.py retry.yml`. The smoke test times out twice and
then succeeds on attempt three. Run the migration review on this guide before
sharing an updated snippet.
