# Example SDK 2.0 API reference

The included Python implementation applies this policy to a callable.

## Retry configuration

`max_retries` is the number of retries after the first attempt.
It replaces `retry_count` from 1.x. Use a non-negative integer.

```yaml
max_retries: 3
backoff_seconds: 0.1
```

`backoff_seconds` is the constant delay between attempts. It defaults to 0.
A value of 0 for `max_retries` runs the operation once.

The SDK retries `TimeoutError` and propagates other exceptions immediately.
If all attempts time out, it raises the last timeout. Only retry operations
whose effects are safe to repeat.

Use `RetryPolicy.from_yaml(path).execute(operation)` from `example_sdk.py`
or run `python example_sdk.py retry.yml` for an offline smoke test.
