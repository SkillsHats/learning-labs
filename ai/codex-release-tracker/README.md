# Investigate a missing release

You’re preparing release notes. The project changelog contains two versions, but the small Python tool that summarizes it prints just one. This is the starter for Episode 1 of the SkillsHats Codex course. Its end-of-file bug is intentional.

## Run the starter

From the root of your Learning Labs checkout, run these commands with Python 3. The lab uses the standard library.

```sh
cd ai/codex-release-tracker
python3 releases.py
python3 -m unittest -v
```

Open `CHANGELOG.md` and compare its headings with the command output. The starter prints this single row and exits normally.

```text
0.3.0  Add release summaries.
```

The test for a trailing blank line passes. The test for an entry ending at the end of the file fails. The command and tests also work if you want to investigate the Python code yourself.

## Investigate with Codex

Start your configured Codex client in this lab directory. Try the same first request as the video:

> The release list is missing an entry that appears in the changelog. Reproduce the problem and show me the evidence before editing.

Once you’ve reviewed the evidence, ask for a fix in `releases.py`. Keep the original changelog and test expectations so you can independently verify the change.

## Check the result

Run the same two Python commands again. The list should now match the changelog, in order, and both tests should pass.

```text
0.3.0  Add release summaries.
0.2.0  List tagged releases.
```

Run `git diff -- releases.py` to inspect the change. As a further check, try a third entry in a copy of the changelog and predict what happens with and without a blank line at the end.
