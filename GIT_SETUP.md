# GitHub setup (owner steps)

These steps were **not run**: they need your GitHub login. Run them yourself in a terminal (or ask Claude Code to run them, one command at a time).

## 0. Decide first
- **Where does the repository live?** Personal GitHub or the Salesforce GitHub Enterprise? The material includes internal training content (the official use case text, customer inspiration details). Check what your company allows before pushing to a personal account. Keep the repository **private**.
- **Who are the collaborators?** Collect their GitHub usernames.

## 1. Work outside iCloud
A `.git` folder inside iCloud Drive can cause sync conflicts and corrupt history. Copy the project to a normal folder and initialize git there:

```
mkdir -p ~/Dev
cp -R "$HOME/Library/Mobile Documents/com~apple~CloudDocs/Documents/Dev/Claude/Seattle Capstone" ~/Dev/home-advisor-capstone
cd ~/Dev/home-advisor-capstone
```

## 2. Edit CODEOWNERS
Replace `YOUR_GITHUB_USERNAME` in `.github/CODEOWNERS` with your username.

## 3. Check before the first commit
```
git init -b main
git add .
git status          # review the file list
git diff --cached --stat
```
Make sure no passwords, tokens, auth URLs, event recordings, transcripts or kickoff decks are listed. The `.gitignore` already blocks `.sf/`, `.sfdx/`, `.env` and local Claude settings.

## 4. Commit and create the private repository
```
git commit -m "Initial import: Home Advisor Capstone V5"
gh auth login
gh repo create home-advisor-capstone --private --source=. --remote=origin --push
```

## 5. Add collaborators (they can push branches and open pull requests)
```
gh api -X PUT repos/<OWNER>/home-advisor-capstone/collaborators/<USERNAME> -f permission=push
```
Repeat per person. They receive an invitation to accept.

## 6. Require your approval before merging
Save as `protection.json`:
```json
{
  "required_status_checks": null,
  "enforce_admins": false,
  "required_pull_request_reviews": {
    "required_approving_review_count": 1,
    "require_code_owner_reviews": true,
    "dismiss_stale_reviews": true
  },
  "restrictions": null,
  "allow_force_pushes": false,
  "allow_deletions": false
}
```
Apply it:
```
gh api -X PUT repos/<OWNER>/home-advisor-capstone/branches/main/protection --input protection.json
```
Effect: nobody can push straight to `main`, every PR needs one approval and a review from the code owner (you). `enforce_admins: false` lets you, as owner, merge your own PRs; set it to `true` if you want the rule to apply to you as well (then someone else must approve your PRs).

**Plan caveat (verify):** branch protection on a **private** repository may require a paid plan (GitHub Pro, Team or Enterprise). On the free plan the API call can fail or the rule may not be enforced. Check GitHub's branch protection documentation for your plan. If it is not available, options are an upgrade, or an organization on a plan that supports it.

## 7. Daily flow for collaborators
```
git clone <repo-url>
git checkout -b feature/<short-name>
# work, commit
git push -u origin feature/<short-name>
gh pr create --fill       # or open the PR on github.com
```
You review and approve; only then the PR is merged.
