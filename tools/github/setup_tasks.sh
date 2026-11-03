#!/usr/bin/env bash
# Creates labels, one issue per task (skips existing ones) and the GitHub Project board.
# Run from the repository root:  bash tools/github/setup_tasks.sh
# Needs: gh auth refresh -h github.com -s project   (once, for the Project board)
set -euo pipefail
REPO="LeandroHotmail/home-advisor-capstone"
OWNER="LeandroHotmail"
DIR="$(cd "$(dirname "$0")" && pwd)"

label(){ gh label create "$1" --color "$2" --description "$3" --repo "$REPO" --force >/dev/null; }
label "area:1" "1D76DB" "1. Use case"
label "area:2" "0E8A16" "2. Solution design"
label "area:3" "5319E7" "3. Testing"
label "area:4" "B60205" "4. Security"
label "area:5" "FBCA04" "5. Business impact"
label "area:6" "D93F0B" "6. Presentation"
label "area:case" "006B75" "Case requirement"
label "area:ops" "BFD4F2" "Operations"
label "priority:high" "B60205" "Priority high"
label "priority:medium" "FBCA04" "Priority medium"
label "priority:low" "C5DEF5" "Priority low"

URLS=()
issue(){ # id title labels assignee state
  local n; n=$(gh issue list --repo "$REPO" --state all --search "[$1] in:title" --json number,title --jq ".[] | select(.title | startswith(\"[$1]\")) | .number" | head -1)
  if [ -z "$n" ]; then
    local args=(--repo "$REPO" --title "[$1] $2" --body-file "$DIR/issues/$1.md" --label "$3")
    [ -n "$4" ] && args+=(--assignee "$4")
    url=$(gh issue create "${args[@]}"); n=${url##*/}; echo "created #$n [$1]"
    [ "$5" = "Done" ] && gh issue close "$n" --repo "$REPO" --comment "Done before the board was created." >/dev/null
  else echo "exists  #$n [$1]"; fi
  URLS+=("https://github.com/$REPO/issues/$n")
}

issue "T01" "Remove the pre-recorded demo fallback from all material" "area:6,priority:high" "@me" "Done"
issue "T02" "Confirm the Team 1 roster (Cael Tarifa joins, Wirland Filho moves to Team 3) and update guides and decks" "area:6,priority:high" "@me" "Done"
issue "T03" "Write the Business Value Statement with ROI (volume, cost per contact, 20% deflection, AOV uplift)" "area:5,priority:high" "@me" "Done"
issue "T04" "Choose the consumption model (Flex Credits, outcome-based or AELA) with rationale and a per-conversation estimate" "area:5,priority:high" "@me" "Done"
issue "T05" "Write the deployment plan: sandbox, UAT, production, catalog API via Named Credential, rollout by brand, change management" "area:5,priority:high" "@me" "Done"
issue "T06" "Write the performance tracking and optimization plan (metrics and user feedback)" "area:5,priority:high" "@me" "Done"
issue "T07" "Explain Data 360 in the roadmap: not in the pilot, needed for the Design Consultant" "area:2,priority:high" "@me" "Done"
issue "T08" "Run the Testing Center pilot (6 cases) and calibrate subagent and action names" "area:3,priority:high" "@me" "Done"
issue "T09" "Run the 140-case Testing Center suite and record the pass rate per category" "area:3,priority:high" "@me" "Done"
issue "T10" "Add bias and perturbation tests (about 15 cases)" "area:3,priority:medium" "" "Done"
issue "T12" "Configure the session timeout to 30 minutes or more" "area:case,priority:medium" "@me" "Done"
issue "T13" "Configure the Omni-Channel route; optionally publish to web chat (MIAW)" "area:2,priority:medium" "@me" "Done"
issue "T14" "Align the roadmap with Williams Sonoma capabilities (self-scheduling, returns, split delivery) and the Personal Design Consultant" "area:5,priority:medium" "@me" "Done"
issue "T15" "Agree roles: equal presentation parts, DS/FDE on the build, managers on the engagement" "area:6,priority:high" "" "Done"
issue "T16" "Build the final deck on the Capstone Slide Deck Template (30 to 35 min)" "area:6,priority:high" "@me" "Done"
issue "T18" "Rehearse the live demo and the Q&A (KPIs, ROI, security, data governance, consumption, APIs) with a recovery plan" "area:6,priority:high" "" "In progress"
issue "T19" "Write and run the 30-question golden set (90% accuracy KPI)" "area:3,priority:high" "@me" "Done"
issue "T20" "Agree the definitions of common inquiry, deflection and accuracy" "area:1,priority:high" "" "In progress"
issue "T23" "After approval: hibernate Data Cloud in the demo org" "area:ops,priority:low" "@me" "To do"
issue "T24" "Publish the agent on an Experience Cloud site with Enhanced Chat (activate a version, Omni-Channel queue, Messaging channel with 30+ min timeout, Embedded Service deployment)" "area:2,priority:high" "@me" "Done"
issue "T25" "Deploy the Home Advisor Lightning app (tabs, list views, App Access permission set) to show the data the agent reads" "area:2,priority:medium" "@me" "Done"
issue "T26" "Design the Home Advisor Store storefront with product and store images" "area:2,priority:high" "@me" "Done"
issue "T27" "Set up observability (Agentforce Analytics, traces) and measure end-to-end latency on 5 prompts" "area:3,priority:medium" "" "To do"
issue "T28" "Script fixes: bundle within budget with the total shown, unused variables removed, Portuguese input retested" "area:3,priority:medium" "" "In progress"
issue "T29" "Give the team access: GitHub collaborators, reps in the org and a friendly rep name in the chat" "area:ops,priority:medium" "@me" "Done"
issue "T30" "Capstone surprise twist 3: hit a 5-second response target (Mandatory Performance Constraint)" "area:2,priority:high" "" "Done"
issue "T31" "Test Version 6b for the latency twist: regression, golden set and 140-case suite (check the version in the suite header)" "area:3,priority:high" "" "Done"
issue "T32" "Panel story for the latency twist: we stay on Version 5, with measured numbers, what we tried (V6, V6b) and the plan" "area:6,priority:high" "@me" "To do"
issue "T33" "Known issue on Version 5: the bundle total can be wrong or over budget. Decide the fix (Apex-only pre-pick, Wed 11-04) or protect the demo" "area:3,priority:high" "@me" "To do"
issue "T34" "After the presentation: delete agent Version 6, BundleBuilderAction and Room_Bundle_Summary_Fast from the org; rework or close PR #67" "area:ops,priority:medium" "@me" "To do"

# GitHub Project board (Projects v2)
NUM=$(gh project list --owner "$OWNER" --format json --jq '.projects[] | select(.title=="Home Advisor Capstone") | .number' | head -1)
if [ -z "$NUM" ]; then
  NUM=$(gh project create --owner "$OWNER" --title "Home Advisor Capstone" --format json --jq .number)
  gh project field-create "$NUM" --owner "$OWNER" --name "Due date" --data-type DATE >/dev/null
  gh project field-create "$NUM" --owner "$OWNER" --name "Priority" --data-type SINGLE_SELECT --single-select-options "High,Medium,Low" >/dev/null
  gh project link "$NUM" --owner "$OWNER" --repo "$REPO" >/dev/null || true
fi
for u in "${URLS[@]}"; do gh project item-add "$NUM" --owner "$OWNER" --url "$u" >/dev/null || true; done
echo "Project board: https://github.com/users/$OWNER/projects/$NUM"
