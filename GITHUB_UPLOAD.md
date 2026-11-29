# Upload this project to GitHub

## GitHub website

1. Extract the project ZIP. It contains a folder named `splunk-siem-lab`.
2. Open your [Cybersecurity Investigation Portfolio](https://github.com/saurabhp1508/Cybersecurity-Investigation-Portfolio).
3. Choose **Add file → Upload files**, then drag the extracted folder into
   the upload area. Confirm that each path begins with `splunk-siem-lab/`.
4. Commit with the message `Add Splunk SIEM authentication lab`.
5. Open the project folder on GitHub and verify that the README and the
   report render and that the sample CSV and searches are present.

See [GitHub's file upload documentation](https://docs.github.com/en/repositories/working-with-files/managing-files/adding-a-file-to-a-repository).

## Git command line

Copy the extracted folder into your local clone. Run these commands
from the root of the clone:

```bash
git status --short
git add -- splunk-siem-lab/
git diff --cached --name-only
git commit -m "Add Splunk SIEM authentication lab"
git push origin HEAD
```

Before committing, check that the staged list contains only the files you
intend to publish. If you pushed a feature branch, open a pull request.

## Link from the portfolio README

```markdown
- [Splunk SIEM Authentication Lab](splunk-siem-lab/) — synthetic Windows authentication logs, Splunk searches, dashboard preview, and investigation report.
```
