# Worked example: Dolce Borgo

An invented case used to test Vision. Every number is an assumption; there is no real shop and no real data.

**Problem.** A neighbourhood pastry shop in Turin (two employees plus the owner) saw afternoon sales (3pm to 7pm) fall from about 600 to 420 EUR a day after a coffee chain opened 200 metres away. Mornings hold at about 900 EUR. Budget 1,500 EUR, horizon 3 months. Goal: afternoon back to at least 550 EUR a day without losing the morning.

Run the simulation yourself:

```bash
python3 simulation.py
```

## What Vision answered

1. **The choice.** A hot fresh bake every day at 4pm, something the chain does not have, plus a 1 EUR afternoon voucher for morning customers. About 1,200 EUR, with 300 EUR left as a buffer. First step: one test week with a single product and 100 vouchers, counting how many come back.
2. **Why it holds.** It reaches the goal in about 8 simulated futures out of 10; in the worst 10% it still lands around 528 EUR, well above today's 420. It struggles mainly when the team executes poorly, and even then it holds in about 7 out of 10.
3. **Discarded.**
   - *Wait*: never reaches 550.
   - *20% afternoon discount*: pulls about 90 EUR a day away from the morning, and the chain wins a price war.
   - *Orders only*: 8 out of 100.
   - *Voucher only*: 26 out of 100.
4. **Disturbance: medium.** Course signals for the first two weeks: how many vouchers come back (fewer than 1 in 20 is a warning) and whether the 4pm bake sells out. It would change its mind if it turned out that customers left for the chain's seating and wifi, not for the product.
5. **To verify.** Every number; the case is invented.

## The error Vision caught

On the first run the voucher looked like the best single strategy (68% of futures). Redoing the maths with code in step 7, Vision noticed it had forgotten the voucher's own cost and the customers who would have come anyway. Corrected, the voucher alone dropped to 26%; combined with the 4pm bake in the repair step (step 5) it rose to 80%. Both versions are kept in `simulation.py` (`voucher_naive` and `voucher`) so you can see the difference. Without the verification step, Vision would have handed over the wrong answer.

| strategy | median | worst 10% | best 10% | hits 550 | morning |
|---|---|---|---|---|---|
| wait | 438 | 398 | 476 | 0% | 900 |
| 20% discount | 549 | 469 | 641 | 49% | 810 |
| signature snack | 539 | 480 | 618 | 42% | 900 |
| orders | 494 | 449 | 546 | 8% | 900 |
| voucher (naive) | 579 | 506 | 678 | 68% | 900 |
| voucher (fixed) | 520 | 469 | 581 | 26% | 900 |
| snack + orders | 563 | 500 | 651 | 59% | 900 |
| **snack + voucher** | **600** | **528** | **697** | **80%** | **900** |
