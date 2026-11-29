# Add the analyzer to your GitHub portfolio

Extract the ZIP. In your Cybersecurity Investigation Portfolio repository,
select **Add file → Upload files** and drag in the extracted
`python-security-log-analyzer` folder. Commit as
`Add Python security log analyzer`. Open the project folder and check that
the README, sample output and PDF report are visible.

If you have a local clone, copy the extracted folder into it and run from
the clone root:

```bash
git add -- python-security-log-analyzer/
git diff --cached --name-only
git commit -m "Add Python security log analyzer"
git push origin HEAD
```

Check the staged files before committing. Open a pull request if you pushed
a feature branch.

Add to the portfolio README:

```markdown
- [Python Security Log Analyzer](python-security-log-analyzer/) — Detects repeated login failures and generates a Markdown triage report from synthetic logs.
```
