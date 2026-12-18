# Quick commerce in India: data and charts

`data/qcommerce_quarterly.csv` has quarterly order value, dark stores and adjusted EBITDA for Blinkit (Eternal) and Instamart (Swiggy). `make_charts.py` turns it into the three PNGs in `charts/`.

## Key numbers (Jan–Mar 2025 → Jul–Sep 2026)

| | Blinkit | Instamart |
|---|---|---|
| Dark stores | 1,301 → 2,751 (+111%) | 1,021 → 1,240 (+21%) |
| Order value (Rs cr) | 7,363 → 20,940 NOV (+184%) | 4,670 → 9,230 GOV (+98%) |
| Order value per store per quarter | Rs 5.7 cr → 7.6 cr | Rs 4.6 cr → 7.4 cr |
| Adjusted EBITDA, latest quarter | +Rs 184 cr | −Rs 895 cr |

## Caveats to state in the story

- **Different metrics.** Blinkit reports net order value (NOV, after discounts) and stopped publishing gross order value after Jan–Mar 2025. Instamart's headline figure is gross order value (GOV), and its NOV was about 70% of GOV in Jul–Sep 2025. So compare each company's growth, not the two companies' levels.
- **Derived values.** The `value_status` column marks which figures are derived. Blinkit's Q4FY25–Q3FY26 NOV is back-calculated from the growth rates Eternal published. Instamart's Q4FY24–Q3FY25 and Q1FY26 GOV is orders × average order value, both taken from Swiggy's letters, which is Swiggy's own definition of GOV. Its Q1FY27 GOV and stores are back-calculated from Q2FY27 growth.
- **Sources.** Swiggy's Q4FY24–Q2FY26 figures come straight from its shareholder letters (pages 7). Later Swiggy figures and all Blinkit figures come from press coverage of the letters (Upstox, Inc42, Entrackr, Multibagg, DarkStoreTracker). Check them against the original letters on NSE/BSE before publishing.
