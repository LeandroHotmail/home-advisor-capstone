T, F = True, False


def diagram(s):
    """5-subagent grid: 3 on top, 2 centred below. Same shape ids in both decks."""
    s.text(913, ["Discover & Recommend", "find_products, build_bundle"])
    s.text(914, ["Availability & Delivery", "lookup_stock"])
    s.text(915, ["Order Status", "check_order_status (verifies inside)"])
    s.text(916, ["Store FAQ", "lookup_faq"])
    s.move(916, x=1380400)
    s.text(917, ["Escalation", "Omni-Channel route pending"])
    s.move(917, x=3006800, y=2840000)
    s.delete(918)
    s.text(911, ["Agent Router (start_agent): runs on every message"])
