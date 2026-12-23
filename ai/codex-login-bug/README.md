# Why does Maya’s account disappear?

Copy this whole starter folder into a fresh directory called `login-lab`, including .gitignore. Open it in your editor. In a terminal inside that copy, use Python 3.8 or later, Git and a signed-in Codex CLI. No Python packages or server required. Check that you are in the copy before initializing Git. If your Python launcher is `py -3`, substitute it for `python3`.

```sh
git init
git add .gitignore README.md login.py test_login.py
git -c user.name=Lab -c user.email=lab@example.test commit -m "Starter"
git status --short
python3 login.py maya@example.test MAYA@example.test Sam@example.test
python3 -m unittest -v
codex
```

The demo rebuilds its in-memory accounts every run. Maya should match twice and Sam once. The starter misses the second lookup even though four tests pass. This app treats ASCII email addresses as case insensitive and ignores surrounding spaces. Registering the same key twice must preserve the original account and raise ValueError. Unknown addresses must stay unmatched. Only the lookup part of login is modeled.

Start by having Codex add one failing regression test to test_login.py without changing login.py. Review the assertion and run it yourself. Then ask for a fix. Compare the changes with `git diff HEAD` and check for extra files with `git status --short`. Rerun both Python commands. Try a different case for Sam and a name that does not exist. Save your work separately and use a fresh starter copy to reset.
