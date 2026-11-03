"""Checks HomeAdvisor.agent against the Agent Script rules we learned the hard way (PROJECT_STATE.md §5).

Reports tabs and indents that are not multiples of 3, nested if/else, an outbound_route_name without flow://,
apex:// targets with no class in force-app/main/default/classes, and action output names with no matching
@InvocableVariable. Standard library only. Exits 1 on any finding.
Usage: python3 tools/check_agent_script.py [path/to/file.agent ...]  (default: HomeAdvisor.agent)
"""
import os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SFDX = os.path.join(ROOT, "04 SFDX Project")
AGENT = os.path.join(SFDX, "force-app/agent/aiAuthoringBundles/HomeAdvisor/HomeAdvisor.agent")
CLASSES = os.path.join(SFDX, "force-app/main/default/classes")

IF_RE = re.compile(r"^(if|elif|else)\b.*:$")
TARGET_RE = re.compile(r'^target:\s*"apex://([^"]+)"')
ROUTE_RE = re.compile(r'^outbound_route_name:\s*"?([^"]*)"?')
# @InvocableVariable(...) public Type name;  (annotation on the same line or the line above)
VAR_RE = re.compile(r"@InvocableVariable\s*(?:\((?:[^)']|'[^']*')*\))?\s*(?:public|global)\s+[^;=]*?(\w+)\s*;")


def ranges(nums):
    """[3, 4, 5, 9] -> ['3-5', '9']"""
    out, start = [], None
    for i, n in enumerate(nums):
        if start is None:
            start = n
        if i + 1 == len(nums) or nums[i + 1] != n + 1:
            out.append(str(start) if start == n else "%d-%d" % (start, n))
            start = None
    return out


def parse(lines):
    """Indent tree of the structural lines: (lineno, text, children). Text under `key: |` is skipped."""
    root = (0, "", [])
    stack = [(-1, root)]
    literal = None  # indent of a `key: |` line while we are inside its text
    for n, raw in enumerate(lines, 1):
        text = raw.strip()
        if not text or text.startswith("#"):
            continue
        indent = len(raw) - len(raw.lstrip(" \t"))
        if literal is not None:
            if indent > literal:
                continue
            literal = None
        while stack[-1][0] >= indent:
            stack.pop()
        node = (n, text, [])
        stack[-1][1][2].append(node)
        stack.append((indent, node))
        if text.endswith(": |"):
            literal = indent
    return root


def invocable_vars(cls):
    return set(VAR_RE.findall(open(os.path.join(CLASSES, cls + ".cls")).read()))


def check(path):
    lines = open(path).read().splitlines()
    name = os.path.basename(path)
    found = []

    tabs = [n for n, l in enumerate(lines, 1) if "\t" in l[:len(l) - len(l.lstrip())]]
    if tabs:
        found.append("lines %s: tab in indent (use 3 spaces)" % ", ".join(ranges(tabs)))
    odd = [n for n, l in enumerate(lines, 1)
           if l.strip() and "\t" not in l and (len(l) - len(l.lstrip(" "))) % 3]
    if odd:
        found.append("lines %s: indent is not a multiple of 3 spaces" % ", ".join(ranges(odd)))

    def walk(node, in_if):
        n, text, children = node
        is_if = bool(IF_RE.match(text))
        if is_if and in_if:
            found.append("line %d: nested if/else, use a flat condition with and/or" % n)
        m = ROUTE_RE.match(text)
        if m and not m.group(1).startswith("flow://"):
            found.append('line %d: outbound_route_name must be "flow://ApiName" (a plain name fails silently)' % n)
        target = next((TARGET_RE.match(c[1]).group(1) for c in children if TARGET_RE.match(c[1])), None)
        if target:
            if not os.path.exists(os.path.join(CLASSES, target + ".cls")):
                found.append("line %d: apex://%s has no class in force-app/main/default/classes" % (n, target))
            else:
                names = invocable_vars(target)
                for c in children:
                    if c[1] == "outputs:":
                        for out in c[2]:
                            field = out[1].split(":")[0].strip('"')
                            if field not in names:
                                found.append("line %d: output %s has no @InvocableVariable in %s.cls" % (out[0], field, target))
        for c in children:
            walk(c, in_if or is_if)

    walk(parse(lines), False)
    for f in found:
        print("%s: %s" % (name, f))
    return found


if __name__ == "__main__":
    paths = sys.argv[1:] or [AGENT]
    total = sum(len(check(p)) for p in paths)
    print("%d finding(s)" % total if total else "No findings")
    sys.exit(1 if total else 0)
