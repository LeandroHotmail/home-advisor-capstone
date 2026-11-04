#!/bin/bash
# Deploy the current code to ha-sandbox and publish HomeAdvisor.agent as a new agent version (left Inactive).
# Steps: Agent Script check, validate force-app/main with HomeAdvisorTests (dry run), deploy it with the same
# tests, publish the authoring bundle, show the new version number. Stops at the first failure (the Script check
# only warns). A failing test stops the dry run before anything changes, and rolls back the real deploy.
# Never activates a version.
#
# Only the .agent file is per version. Apex classes and prompt templates are shared by every version, so
# step 3 also changes what the active version runs.
#
# RunSpecifiedTests needs 75% coverage of every Apex class in force-app/main from HomeAdvisorTests.
# The tests run as the org user and the Apex uses WITH USER_MODE, so the script first assigns that user
# Home_Advisor_Data_Access if missing (without it every query fails with "No such column").
#
# Usage:
#   bash tools/deploy_new_version.sh          # validates, then asks before deploying
#   bash tools/deploy_new_version.sh --yes    # no prompt

set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
SFDX="$ROOT/04 SFDX Project"
ORG="ha-sandbox"
BUNDLE_DIR="force-app/agent/aiAuthoringBundles/HomeAdvisor"
AGENT="Home_Advisor"     # BotDefinition DeveloperName (agent_name in the Script)
STAGED="force-app/main/default/aiAuthoringBundles/$AGENT"  # temporary copy for publish
PERMSET="Home_Advisor_Data_Access"  # field access the tests need
TESTS=(--test-level RunSpecifiedTests --tests HomeAdvisorTests)
YES=0
[ "${1:-}" = "--yes" ] && YES=1

step() { printf '\n== %s\n' "$*"; }
run() { printf '$ %s\n' "$*"; "$@"; }
version() {  # highest VersionNumber of the agent, 0 if none; $1 is an extra filter, e.g. "AND Status = 'Active'"
  sf data query -o "$ORG" --json \
    -q "SELECT VersionNumber FROM BotVersion WHERE BotDefinition.DeveloperName = '$AGENT' ${1:-} ORDER BY VersionNumber DESC LIMIT 1" |
    python3 -c 'import json, sys; r = json.load(sys.stdin)["result"]["records"]; print(r[0]["VersionNumber"] if r else 0)'
}

cd "$SFDX"
BRANCH="$(git branch --show-current)"
NOTE="${BRANCH##*/}"     # results file note: last part of the branch name
echo "Branch ${BRANCH:-detached} @ $(git rev-parse --short HEAD)"
[ -z "$(git status --porcelain -- force-app)" ] || echo "Warning: uncommitted changes in force-app, they will be deployed too."
BEFORE=$(version)
ACTIVE=$(version "AND Status = 'Active'")
echo "Latest $AGENT version in $ORG: v$BEFORE (active: v$ACTIVE). This publish should create v$((BEFORE + 1))."
ORG_USER=$(sf alias list --json | python3 -c 'import json, sys; print(next(a["value"] for a in json.load(sys.stdin)["result"] if a["alias"] == sys.argv[1]))' "$ORG")
HAS_PERMSET=$(sf data query -o "$ORG" --json \
  -q "SELECT Id FROM PermissionSetAssignment WHERE PermissionSet.Name = '$PERMSET' AND Assignee.Username = '$ORG_USER'" |
  python3 -c 'import json, sys; print(json.load(sys.stdin)["result"]["totalSize"])')
[ "$HAS_PERMSET" -gt 0 ] || run sf org assign permset --name "$PERMSET" -o "$ORG"

step "1. Agent Script check (warning only: main also fails the 3-space indent rule; publish compiles the Script)"
run python3 "$ROOT/tools/check_agent_script.py" || echo "Warning: findings above, continuing."

step "2. Validate force-app/main with HomeAdvisorTests (dry run)"
run sf project deploy start --source-dir force-app/main -o "$ORG" --dry-run "${TESTS[@]}" --wait 30

if [ $YES -eq 0 ]; then
  read -r -p "Deploy force-app/main to $ORG (also changes what v$ACTIVE runs) and publish a new version? [y/N] " ok
  case "$ok" in y|Y) ;; *) echo "Stopped, nothing deployed."; exit 0 ;; esac
fi

step "3. Deploy force-app/main with HomeAdvisorTests"
run sf project deploy start --source-dir force-app/main -o "$ORG" "${TESTS[@]}" --wait 30

step "4. Publish $AGENT as a new version"
# publish only finds a bundle named after agent_name in the default package (force-app/main), and the repo
# Script has a placeholder agent user, so publish a temporary copy with the agent's real user
[ ! -e "$STAGED" ] || { echo "Error: $STAGED already exists, remove it first."; exit 1; }
AGENT_USER=$(sf data query -o "$ORG" --json -q "SELECT BotUser.Username FROM BotDefinition WHERE DeveloperName = '$AGENT'" |
  python3 -c 'import json, sys; print(json.load(sys.stdin)["result"]["records"][0]["BotUser"]["Username"])')
trap 'rm -rf "$STAGED"' EXIT
mkdir -p "$STAGED"
sed "s/<YOUR_EINSTEIN_AGENT_USER_USERNAME>/$AGENT_USER/" "$BUNDLE_DIR/HomeAdvisor.agent" > "$STAGED/$AGENT.agent"
cp "$BUNDLE_DIR/HomeAdvisor.bundle-meta.xml" "$STAGED/$AGENT.bundle-meta.xml"
run sf agent publish authoring-bundle --api-name "$AGENT" -o "$ORG"

AFTER=$(version)
step "Done"
echo "Publish retrieved Bot/BotVersion files into force-app; review them with git status before committing."
if [ "$AFTER" -gt "$BEFORE" ]; then
  echo "Test it: python3 \"$ROOT/tools/run_agent_tests.py\" v7 --version $AFTER --note ${NOTE:-cli}"
  echo "New version: v$AFTER (Inactive). Do not run sf agent activate during the freeze."
else
  echo "Warning: latest version is still v$AFTER, check the publish output above."
fi
