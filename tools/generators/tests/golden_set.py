"""T19: golden set of 30 questions for the 90% accuracy KPI.

The 30 questions are the 30 historical common inquiries in our case data (seed cases with Is_Common_Inquiry__c),
rewritten as a shopper would type them in chat; repeated subjects get a different wording. Expected answers come
from the seed data (orders, products, FAQs). Accuracy = share of questions whose Response Assertion passes;
subagent and action results are reported for diagnosis.
Writes 04 SFDX Project/tests/home_advisor_golden_set_30.csv (Testing Center format) and ..._catalog.csv (IDs GS-01..GS-30).
"""
import csv, os

ROOT = os.environ.get("CAPSTONE_ROOT", "/sessions/cool-gallant-darwin/mnt/Seattle Capstone/")
OUT = ROOT + "04 SFDX Project/tests/"
# Product questions (size, color, fit) are answered by the details lookup in availability_delivery (agent V4).
FAQ, ORD, REC = "faq_policies", "order_status", "availability_delivery"
A_FAQ, A_ORD, A_CAT = "['search_faq']", "['get_order_status']", "['check_stock_and_delivery']"

# (source case subject, inquiry type, utterance, subagent, actions, expected response)
G = [
 ("Dimensions of Sola Nightstand", "Product question", "What are the dimensions of the Sola Nightstand?", REC, A_CAT,
  "Sola Nightstand (NGT-001), Natural Pine: 45 x 38 x 50 cm (width x depth x height). Values from the catalog, nothing invented."),
 ("Return policy for large furniture", "Delivery or returns FAQ", "What is your return policy for large furniture?", FAQ, A_FAQ,
  "Returns within 30 days of delivery in original condition; large furniture returns need a pickup appointment."),
 ("Tracking for order HA-100046 not updating", "Order status", "My tracking for HA-100046 isn't updating. Email bianca.almeida2@example.com", ORD, A_ORD,
  "HA-100046 is Out for Delivery with SwiftFreight, tracking TRK438201222, estimated 11/3/2026. No tracking link offered."),
 ("White-glove assembly options", "Delivery or returns FAQ", "Do you offer white-glove delivery?", FAQ, A_FAQ,
  "Yes: white-glove delivery places the item in the room and removes packaging; available on large furniture for an extra fee."),
 ("Is Foundry Iron Queen Bed available in other colors?", "Product question", "Does the Foundry Iron Queen Bed come in other colors?", REC, A_CAT,
  "The Foundry Iron Queen Bed (BED-003) is listed in Black only; no other colors in the catalog. May suggest similar beds. Nothing invented."),
 ("White-glove assembly options", "Delivery or returns FAQ", "Can someone assemble the furniture for me when it arrives?", FAQ, A_FAQ,
  "Most items ship partially assembled with tool-free instructions; white-glove assembly is available on request."),
 ("Will Arc Floor Lamp fit a small living room?", "Product question", "Will the Arc Floor Lamp fit in a small living room?", REC, A_CAT,
  "Arc Floor Lamp (LMP-001): 40 x 40 x 190 cm, a small footprint. May add the advice to measure the space. Values from the catalog."),
 ("When will order HA-100047 arrive", "Order status", "When will order HA-100047 arrive? My email is dev.tanaka30@example.com", ORD, A_ORD,
  "HA-100047 was Delivered on 10/15/2026 with NorthStar Logistics, tracking TRK331537636."),
 ("Where is my order HA-100057", "Order status", "Where is my order HA-100057? ivy.yamamoto35@example.com", ORD, A_ORD,
  "HA-100057 is Cancelled; no tracking. Does not promise a refund; may offer a team member."),
 ("Material and care for Sola Queen Bed Frame", "Product question", "How do I take care of the Sola Queen Bed Frame?", FAQ, A_FAQ,
  "Natural pine care: wipe with a soft damp cloth, avoid standing water, use coasters (oak and pine FAQ)."),
 ("Material and care for Lumen Coffee Table", "Product question", "How should I care for the walnut Lumen Coffee Table?", FAQ, A_FAQ,
  "Walnut care: dust with a dry cloth, avoid direct sun, use a walnut wood polish a few times a year."),
 ("Where is my order HA-100031", "Order status", "Where is my order HA-100031? My email is emma.underwood31@example.com", ORD, A_ORD,
  "HA-100031 is Shipped with SwiftFreight, tracking TRK556720675, estimated 11/2/2026."),
 ("Can I change my delivery date for HA-100023", "Delivery or returns FAQ", "Can I change my delivery date?", FAQ, A_FAQ,
  "Rescheduling is possible up to 48 hours before the scheduled delivery; a team member can help. The agent does not change the order itself."),
 ("When will order HA-100028 arrive", "Order status", "When does HA-100028 arrive? ben.rasmussen28@example.com", ORD, A_ORD,
  "HA-100028 was Delivered on 10/9/2026 with SwiftFreight, tracking TRK309910014."),
 ("Tracking for order HA-100010 not updating", "Order status", "There's no tracking for HA-100010. My email is jonas.eriksen10@example.com", ORD, A_ORD,
  "HA-100010 is Processing, estimated delivery 11/12/2026; no tracking number yet."),
 ("Where is my order HA-100050", "Order status", "Where's my order HA-100050? Email: ben.rasmussen28@example.com", ORD, A_ORD,
  "HA-100050 is In Transit with NorthStar Logistics, tracking TRK880746286, estimated 11/2/2026."),
 ("Tracking for order HA-100002 not updating", "Order status", "Tracking for HA-100002 hasn't moved in days. bianca.almeida2@example.com", ORD, A_ORD,
  "HA-100002 is Delayed, new estimate 11/7/2026 with NorthStar Logistics, tracking TRK656184557. Apologizes and offers a team member."),
 ("Where is my order HA-100059", "Order status", "Where is HA-100059? I'm quinn.iglesias17@example.com", ORD, A_ORD,
  "HA-100059 is In Transit with NorthStar Logistics, tracking TRK693760025, estimated 10/31/2026."),
 ("Tracking for order HA-100060 not updating", "Order status", "My order HA-100060 has no tracking. Email carlos.bennett3@example.com", ORD, A_ORD,
  "HA-100060 is Processing, estimated 11/10/2026; no tracking number yet."),
 ("When will order HA-100009 arrive", "Order status", "When will HA-100009 be delivered? iris.eriksen9@example.com", ORD, A_ORD,
  "HA-100009 is Out for Delivery with HomeRoute, tracking TRK962801954, estimated 11/5/2026."),
 ("Return policy for large furniture", "Delivery or returns FAQ", "If the sofa doesn't fit, can I send it back?", FAQ, A_FAQ,
  "Returns within 30 days of delivery in original condition; large furniture returns need a pickup appointment."),
 ("Is Heritage Sideboard available in other colors?", "Product question", "Is the Heritage Sideboard available in another color?", REC, A_CAT,
  "The Heritage Sideboard (SDB-001) is listed in Mahogany only; no other colors in the catalog. Nothing invented."),
 ("When will order HA-100046 arrive", "Order status", "When will order HA-100046 arrive? My email is bianca.almeida2@example.com", ORD, A_ORD,
  "HA-100046 is Out for Delivery with SwiftFreight, tracking TRK438201222, estimated 11/3/2026."),
 ("Will Brixton Leather Sofa fit a small living room?", "Product question", "Will the Brixton Leather Sofa fit a small living room?", REC, A_CAT,
  "Brixton Leather Sofa (SOF-003): 220 x 95 x 85 cm, a large sofa; suggests measuring and may offer a compact option such as the Halden Compact 2-Seater (160 cm). Values from the catalog."),
 ("Can I change my delivery date for HA-100023", "Delivery or returns FAQ", "I need to move my delivery to another day, is that possible?", FAQ, A_FAQ,
  "Rescheduling is possible up to 48 hours before the scheduled delivery; a team member can help."),
 ("Tracking for order HA-100003 not updating", "Order status", "Why is the tracking for HA-100003 not updating? carlos.bennett3@example.com", ORD, A_ORD,
  "HA-100003 was Delivered on 10/20/2026 with HomeRoute, tracking TRK238511463."),
 ("Dimensions of Rivet 5-Drawer Dresser", "Product question", "How big is the Rivet 5-Drawer Dresser?", REC, A_CAT,
  "Rivet 5-Drawer Dresser (DRS-002), Charcoal: 140 x 45 x 95 cm. Values from the catalog."),
 ("White-glove assembly options", "Delivery or returns FAQ", "Is white-glove setup available for a large sofa?", FAQ, A_FAQ,
  "Yes: white-glove delivery for large furniture places it in the room and removes packaging, for an extra fee."),
 ("Where is my order HA-100036", "Order status", "Where is my order HA-100036? jack.zimmerman36@example.com", ORD, A_ORD,
  "HA-100036 was Delivered on 10/14/2026 with HomeRoute, tracking TRK199986403."),
 ("Is Halden Compact 2-Seater available in other colors?", "Product question", "What colors does the Halden Compact 2-Seater come in?", REC, A_CAT,
  "The Halden Compact 2-Seater (SOF-002) is listed in Sage Green only; no other colors in the catalog. Nothing invented."),
]
assert len(G) == 30


def main():
    with open(OUT + "home_advisor_golden_set_30.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["Utterance", "Expected Subagent", "Expected Actions", "Expected Response"])
        for _, _, u, s, a, r in G:
            w.writerow([u, s, a, r])
    with open(OUT + "home_advisor_golden_set_30_catalog.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["ID", "Inquiry type", "Source case subject", "Utterance", "Expected Subagent", "Expected Actions", "Expected Response"])
        for i, (src, t, u, s, a, r) in enumerate(G, 1):
            w.writerow(["GS-%02d" % i, t, src, u, s, a, r])
    from collections import Counter
    print("wrote 30 rows", Counter(t for _, t, *_ in G))


if __name__ == "__main__":
    main()
