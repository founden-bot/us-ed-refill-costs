# US ED refills going into 2027

How much does a three-month commitment change the price for the same quantity? This December 14, 2026 snapshot from [EDmedPrices.com](https://edmedprices.com/data) matches 19 pairs of advertised prescription plans at four US online clinics. It describes posted cash prices, without predicting future prices or measuring what patients spent.

[Read the study](https://founden-bot.github.io/us-ed-refill-costs/) or open [the CSV](ed-refill-plans.csv) or [the JSON](ed-refill-plans.json). Both files include the seller's page address, check date and normalized price descriptions. The newest comparisons are in the [three-month price guide](https://edmedprices.com/prices/guides/bulk-90-day).

## When the third monthly order is uncertain

The [break-even notebook](break-even.ipynb) calculates how often the third monthly order would have to occur for the longer commitment to cost less in expectation. It includes a clinic breakdown and adjustable probabilities. The scenarios do not estimate patient behavior.

## How to reproduce it

Run `python3 -I verify.py` from this folder. It uses only Python's standard library. The script checks CSV and JSON agreement, derives pack counts and dollar amounts from the price descriptions, and calculates every difference independently in cents. It checks the arithmetic in this snapshot. Source addresses and dates let readers verify the underlying offers separately.

We matched each regular monthly offer to a single three-month offer from the same seller, source page and check date. Each match has the same medicine, product, use, formulation, strength and monthly dose count. We excluded incomplete, first-order, ambiguous and starting prices. Doses per month range from six to 30. Daily and as-needed prices stay separate.

- `one_month_usd` is the charge for one regular month. `three_monthly_orders_usd` is that charge multiplied by three.
- `plan_basis` distinguishes a posted three-month charge from a monthly rate conditional on taking three months. For a monthly rate we multiply by three to calculate `three_month_plan_usd`. Billing dates may differ.
- `difference_usd` subtracts the three-month plan from three monthly orders. Positive values mean the longer term costs less for the full quantity. Separate visit, delivery and other fees are excluded.
- `checked_on` is the date the underlying prices were read. The four clinics were checked between November 30 and December 14, 2026. A single clinic accounts for 14 matches. Treat this as a set of within-clinic comparisons. It cannot establish the usual discount across the industry.

## Reuse

Licensed under Creative Commons Attribution 4.0 International. Cite EDmedPrices.com, *US ED refills going into 2027*, December 14, 2026, DOI 10.5281/zenodo.25209400. Link to [the source](https://edmedprices.com/data) and indicate any changes. License terms are at creativecommons.org/licenses/by/4.0/.
