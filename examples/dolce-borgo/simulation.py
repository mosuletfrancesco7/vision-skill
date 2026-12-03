# Vision worked example: "Dolce Borgo", an invented neighbourhood pastry shop.
# Afternoon sales (3pm to 7pm) fell from about 600 to 420 EUR a day after a coffee chain
# opened 200 metres away. Budget 1,500 EUR, horizon 3 months.
# Goal: afternoon back to at least 550 EUR a day without losing the morning (about 900 EUR).
#
# Every parameter below is an ASSUMPTION: the case is invented and there is no real data.
# The point is the method: same disturbance for every strategy, many futures, then discard.
import random
import statistics as st

random.seed(7)
N = 20000
BASE_AFTERNOON, BASE_MORNING, TARGET = 420, 900, 550


def disturbance():
    """Factors the shop does not control."""
    return dict(
        novelty_fades=random.uniform(0, 60),        # EUR/day that return on their own as the chain's novelty fades
        chain_reacts=random.random() < 0.25,         # the chain launches afternoon promotions
        weather_season=random.uniform(-40, 30),      # heat/cold, tourism, school calendar
        execution=random.uniform(0.5, 1.1),          # how well the team actually carries out the plan
        word_of_mouth=random.uniform(0.6, 1.4),
    )


def drift(d):
    return d["novelty_fades"] + d["weather_season"]


def wait(d):
    afternoon = BASE_AFTERNOON + drift(d) - (30 if d["chain_reacts"] else 0)
    return afternoon, BASE_MORNING, 0


def discount(d):
    # 20% off from 3pm to 7pm; volume +20..60%; 5..15% of morning spending slides to the discounted hours
    volume = 1 + random.uniform(0.2, 0.6) * d["word_of_mouth"]
    slide = BASE_MORNING * random.uniform(0.05, 0.15)
    afternoon = (BASE_AFTERNOON * volume + slide) * 0.8 + drift(d)
    if d["chain_reacts"]:
        afternoon -= 60  # a price war the chain wins
    return afternoon, BASE_MORNING - slide, 400


def signature_snack(d):
    # a hot fresh bake every day at 4pm, something the chain does not have; window display and local social media
    effect = random.uniform(60, 200) * d["execution"] * d["word_of_mouth"]
    afternoon = BASE_AFTERNOON + effect + drift(d) - (15 if d["chain_reacts"] else 0)
    return afternoon, BASE_MORNING, 900


def orders(d):
    # cakes and trays on order for offices, birthdays and schools, picked up 3pm to 7pm
    per_week = random.uniform(3, 14) * d["execution"] * d["word_of_mouth"]
    afternoon = BASE_AFTERNOON + per_week * 45 / 6 + drift(d)
    return afternoon, BASE_MORNING, 600


def voucher_naive(d):
    # FIRST VERSION, kept on purpose: forgets the voucher's cost and the customers who would have come anyway
    morning_customers = BASE_MORNING / 4
    use = random.uniform(0.05, 0.20) * d["word_of_mouth"]
    afternoon = BASE_AFTERNOON + morning_customers * use * 5 + drift(d)
    return afternoon, BASE_MORNING, 300


def voucher(d):
    # CORRECTED in step 7: the voucher is worth 1 EUR on an average 5 EUR spend (4 EUR net),
    # and 25% of those who use it would have come anyway
    morning_customers = BASE_MORNING / 4
    use = random.uniform(0.05, 0.20) * d["word_of_mouth"]
    new = morning_customers * use * 0.75
    afternoon = BASE_AFTERNOON + new * 4 - morning_customers * use * 0.25 * 1 + drift(d)
    return afternoon, BASE_MORNING, 300


def snack_plus_orders(d):
    p1, _, _ = signature_snack(d)
    per_week = random.uniform(3, 14) * d["execution"] * d["word_of_mouth"]
    # one team, two initiatives: execution drops by 15%
    afternoon = BASE_AFTERNOON + (p1 - BASE_AFTERNOON) * 0.85 + per_week * 45 / 6 * 0.85
    return afternoon, BASE_MORNING, 1400


def snack_plus_voucher(d):
    # REPAIR in step 5: the voucher points to the 4pm bake (same message, same window)
    p1, _, _ = signature_snack(d)
    p2, _, _ = voucher(d)
    base = BASE_AFTERNOON + drift(d)
    afternoon = base + (p1 - base) + (p2 - base) * 0.8
    return afternoon, BASE_MORNING, 1200


def run(strategy, execution=None):
    afternoons, mornings = [], []
    for _ in range(N):
        d = disturbance()
        if execution is not None:
            d["execution"] = execution
        a, m, _ = strategy(d)
        afternoons.append(a)
        mornings.append(m)
    afternoons.sort()
    return dict(
        median=st.median(afternoons),
        worst10=afternoons[N // 10],
        best10=afternoons[9 * N // 10],
        hit=sum(a >= TARGET for a in afternoons) / N,
        morning=st.mean(mornings),
    )


if __name__ == "__main__":
    strategies = [
        ("wait", wait),
        ("20% discount", discount),
        ("signature snack", signature_snack),
        ("orders", orders),
        ("voucher (naive)", voucher_naive),
        ("voucher (fixed)", voucher),
        ("snack + orders", snack_plus_orders),
        ("snack + voucher", snack_plus_voucher),
    ]
    print(f"{'strategy':18s} {'median':>6s} {'worst10%':>8s} {'best10%':>7s} {'hits 550':>8s} {'morning':>7s}")
    for name, f in strategies:
        r = run(f)
        print(f"{name:18s} {r['median']:6.0f} {r['worst10']:8.0f} {r['best10']:7.0f} {r['hit']:8.0%} {r['morning']:7.0f}")
    print()
    for e in (0.6, 1.0):
        print(f"snack + voucher with execution {e}: hits 550 in {run(snack_plus_voucher, e)['hit']:.0%} of futures")
