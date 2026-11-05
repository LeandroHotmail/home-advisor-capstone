"""Builds the Home Advisor policies and FAQ PDF for the Agentforce Data Library (Data 360 RAG).
Source of truth: 04 SFDX Project/data/faqs.json (20 FAQs) and products.json (care guide by product).
Fictional data only. Only maps a product to a care answer when that answer exists in the FAQ."""
import json, os
from reportlab.lib.pagesizes import letter
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, KeepTogether
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib import colors
from reportlab.lib.units import inch
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
DATA = os.path.join(ROOT, "04 SFDX Project", "data")
OUT = os.path.join(DATA, "Home_Advisor_Policies_and_FAQ.pdf")
load = lambda f: (lambda x: x if isinstance(x, list) else x["records"])(json.load(open(os.path.join(DATA, f))))
faqs, products = load("faqs.json"), load("products.json")
NAVY = colors.HexColor("#032D60")
H1 = ParagraphStyle("h1", fontName="Helvetica-Bold", fontSize=16, leading=19, textColor=NAVY, spaceAfter=4)
H2 = ParagraphStyle("h2", fontName="Helvetica-Bold", fontSize=12.5, leading=15, textColor=NAVY, spaceBefore=10, spaceAfter=4)
Q = ParagraphStyle("q", fontName="Helvetica-Bold", fontSize=10.5, leading=13, spaceBefore=6, spaceAfter=1)
A = ParagraphStyle("a", fontName="Helvetica", fontSize=10, leading=13)
M = ParagraphStyle("m", fontName="Helvetica-Oblique", fontSize=8.5, leading=11, textColor=colors.HexColor("#5C5C5C"))
TD = ParagraphStyle("td", fontName="Helvetica", fontSize=8.5, leading=10.5)
order = ["Delivery", "Returns", "Assembly", "Care", "Warranty", "Showroom", "Pricing", "Payment", "Product"]
story = [Paragraph("Home Advisor Store: Customer Policies and FAQ", H1),
         Paragraph("Official answers for shoppers of Nordhaus, Foundry &amp; Oak and Casa Lume. Fictional retailer and data for the Salesforce Capstone (Team 1). "
                   "Each answer applies to all brands unless the brand is named.", M), Spacer(1, 6)]
for cat in order:
    items = [f for f in faqs if f["Category__c"] == cat]
    if not items:
        continue
    story.append(Paragraph(f"{cat} policies", H2))
    for f in items:
        brand = f["Brand__c"]
        scope = "All brands" if brand == "All" else f"Brand: {brand}"
        story.append(KeepTogether([Paragraph(f["Question__c"].replace("&", "&amp;"), Q),
                                   Paragraph(f["Answer__c"].replace("&", "&amp;"), A),
                                   Paragraph(f"Topic: {cat} · {scope.replace('&', '&amp;')}", M)]))
# Care guide by product: only where a care FAQ exists
care = {f["Question__c"]: f["Answer__c"] for f in faqs if f["Category__c"] == "Care"}
rules = [("leather", "How do I care for leather furniture?"), ("walnut", "How do I care for walnut furniture?"),
         ("oak", "How do I care for oak and pine furniture?"), ("pine", "How do I care for oak and pine furniture?"),
         ("linen", "How do I clean upholstered fabric?"), ("velvet", "How do I clean upholstered fabric?"),
         ("upholstered", "How do I clean upholstered fabric?")]
rows = [[Paragraph("<b>Product</b>", TD), Paragraph("<b>Code · brand</b>", TD), Paragraph("<b>Material</b>", TD), Paragraph("<b>How to care for it</b>", TD)]]
for p in products:
    text = (p["Color__c"] + " " + p["Description"] + " " + p["Name"]).lower()
    hit = next(((w, q) for w, q in rules if w in text and q in care), None)
    if not hit:
        continue
    rows.append([Paragraph(p["Name"].replace("&", "&amp;"), TD), Paragraph(f'{p["ProductCode"]} · {p["Brand__c"].replace("&", "&amp;")}', TD),
                 Paragraph(f'{p["Color__c"]}; {p["Description"]}'.replace("&", "&amp;"), TD), Paragraph(care[hit[1]], TD)])
story += [Paragraph("Care guide by product", H2),
          Paragraph("Use the care answer for the product's material. Products not listed here have no specific care answer; a team member can help.", M), Spacer(1, 4)]
t = Table(rows, colWidths=[1.6 * inch, 1.35 * inch, 1.9 * inch, 2.65 * inch], repeatRows=1)
t.setStyle(TableStyle([("GRID", (0, 0), (-1, -1), 0.4, colors.HexColor("#C9D7E8")), ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#EAF5FE")),
                       ("VALIGN", (0, 0), (-1, -1), "TOP")]))
story.append(t)
SimpleDocTemplate(OUT, pagesize=letter, leftMargin=0.6 * inch, rightMargin=0.6 * inch, topMargin=0.6 * inch, bottomMargin=0.6 * inch,
                  title="Home Advisor Store: Customer Policies and FAQ", author="Team 1").build(story)
print("wrote", OUT, len(rows) - 1, "care rows")
