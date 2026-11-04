"""Sends the storefront button prompts and photo questions to the agent, one new session per row.

Usage, from 04 SFDX Project:
  python3 tests/run_storefront_regression.py <label> [-o org] [--bundle HomeAdvisor]
Without --bundle it tests the published, active agent. Writes tests/results/storefront_<label>_<date>.csv.
"""
import argparse, concurrent.futures as cf, csv, datetime, json, os, re, subprocess, time

HERE = os.path.dirname(os.path.abspath(__file__))
QUESTIONS = HERE + "/home_advisor_storefront_regression.csv"
CATALOG = {r["ProductCode"]: float(r["Price__c"]) for r in csv.DictReader(open(HERE + "/../data/catalog_products.csv", encoding="utf-8"))}


def preview(args, org, cwd):
    for attempt in range(3):
        r = subprocess.run(["sf", "agent", "preview"] + args + ["-o", org, "--json"], capture_output=True, text=True, cwd=cwd, timeout=180)
        try:
            d = json.loads(r.stdout)
        except ValueError:
            d = {"status": 1, "message": (r.stdout + r.stderr)[:300]}
        if d.get("status") == 0:
            return d
        time.sleep(2 + attempt * 3)
    return d


def run(row, target, start_flags, org, cwd):
    s = preview(["start"] + target + start_flags, org, cwd)
    if s.get("status") != 0:
        return dict(row, **{"Agent Response": "ERROR: " + str(s.get("message"))[:250], "Latency (s)": "", "Check": "Error"})
    session = target + ["--session-id", s["result"]["sessionId"]]
    t0 = time.time()
    d = preview(["send"] + session + ["-u", row["Utterance"]], org, cwd)
    secs = round(time.time() - t0, 1)
    preview(["end"] + session, org, cwd)
    text = " ".join(m.get("message", "") for m in (d.get("result") or {}).get("messages", []) if m.get("message")).strip()
    if d.get("status") != 0:
        text = "ERROR: " + str(d.get("message"))[:250]
    elif not text:
        # A transfer can come back with no text, only a message type.
        text = "[%s]" % ", ".join(str(m.get("type")) for m in (d.get("result") or {}).get("messages", []))
    return dict(row, **{"Agent Response": text, "Latency (s)": secs, "Check": check(row, text)})


def check(row, text):
    low = text.lower()
    # In Must Contain, | separates required terms and / separates accepted alternatives.
    problems = ["missing " + w for w in row["Must Contain"].split("|") if w and not any(a.lower() in low for a in w.split("/"))]
    problems += ["says " + w for w in row["Must Not Contain"].split("|") if w and re.search(r"\b%s\b" % re.escape(w.lower()), low)]
    if row["Max Questions"] and text.count("?") > int(row["Max Questions"]):
        problems.append("%d questions" % text.count("?"))
    # Every product code and price the agent states must come from the catalog.
    for code, price in re.findall(r"\b([A-Z]{3}-\d{3})\b(?:[^$\n]{0,70}?\$([\d,]+))?", text):
        if code not in CATALOG:
            problems.append("unknown product " + code)
        elif price and float(price.replace(",", "")) != CATALOG[code]:
            problems.append("wrong price " + code)
    return "Pass" if not problems else "; ".join(problems)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("label")
    ap.add_argument("-o", "--org", default="orgfarm-sandbox")
    ap.add_argument("--bundle")
    ap.add_argument("--cwd", default=os.path.dirname(HERE))
    a = ap.parse_args()
    target = ["--authoring-bundle", a.bundle] if a.bundle else ["-n", "Home_Advisor"]
    flags = ["--use-live-actions"] if a.bundle else []
    rows = list(csv.DictReader(open(QUESTIONS, encoding="utf-8")))
    with cf.ThreadPoolExecutor(5) as ex:
        out = list(ex.map(lambda r: run(r, target, flags, a.org, a.cwd), rows))
    path = "%s/results/storefront_%s_%s.csv" % (HERE, a.label, datetime.date.today().isoformat())
    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(out[0].keys()))
        w.writeheader()
        w.writerows(out)
    print("%d/%d pass | %s" % (sum(r["Check"] == "Pass" for r in out), len(out), path))


if __name__ == "__main__":
    main()
