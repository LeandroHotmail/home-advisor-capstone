"""Google Sites copies of the 4 HTML pages (site restricted to Salesforce).

Rewrites the links between the pages to the published Google Sites pages, so they work inside
a Full page embed (each embed runs in its own frame, so file names and #lang hashes do not carry over).
Everything else is the same page. Run after any rebuild of the 4 pages:
    python3 tools/generators/sites/build_sites.py
Output: "07 Google Sites/" (paste each file into Insert > Embed > Embed code on its page).
"""
import os, re

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
SITE = "https://sites.google.com/salesforce.com/home-advisor-team1"
PAGES = {  # source file -> (Sites page URL, output file)
    "index.html": (SITE, "1_Hub.html"),
    "Home_Advisor_Capstone_Use_Case.html": (SITE + "/use-case", "2_Use_case.html"),
    "Home_Advisor_Capstone_Guide_V7.html": (SITE + "/technical-guide", "3_Technical_guide.html"),
    "Home_Advisor_Demo_Runbook.html": (SITE + "/demo-runbook", "4_Demo_runbook.html"),
}
OUT = os.path.join(ROOT, "07 Google Sites")


def main():
    os.makedirs(OUT, exist_ok=True)
    for src, (_, out) in PAGES.items():
        h = open(os.path.join(ROOT, src), encoding="utf-8").read()
        for name, (url, _) in PAGES.items():
            h = re.sub(r'href="%s(#[^"]*)?"' % re.escape(name), 'href="%s"' % url, h)
        left = re.findall(r'href="([^"#:]+\.html)', h)
        assert not left, (src, left)
        assert "orgfarm.salesforce.com.sandbox" not in h and not re.search(r"password\s*[:=]", h, re.I), src
        open(os.path.join(OUT, out), "w", encoding="utf-8").write(h)
        print("wrote", out, len(h.encode("utf-8")) // 1024, "KB")


if __name__ == "__main__":
    main()
