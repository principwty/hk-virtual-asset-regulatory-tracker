# Hong Kong Virtual Asset Regulatory Tracker

A public-source tracker for Hong Kong virtual asset regulatory developments. The project is designed for a risk, compliance, and assurance audience that needs a concise view of SFC VATP licensing, HKMA stablecoin regime milestones, and key regulatory themes.

## Objective

Show how regulatory change can be monitored, structured, and converted into short management briefings for crypto compliance and fintech risk teams.

## Sources

- SFC virtual asset trading platform lists: https://www.sfc.hk/en/Welcome-to-the-Fintech-Contact-Point/Virtual-assets/Virtual-asset-trading-platforms-operators/Lists-of-virtual-asset-trading-platforms
- HKMA stablecoin issuer regime: https://www.hkma.gov.hk/eng/key-functions/international-financial-centre/stablecoin-issuers/
- Public regulator notices and circulars.

## Quick start

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python src/tracker.py data/regulatory_events.csv
streamlit run app.py
```

## What it demonstrates

- Public-source regulatory monitoring
- Event classification by regulator, risk theme, control implication, and review status
- Briefing-note style output for non-technical stakeholders
- Careful treatment of source dates and limitations

## Current tracked themes

- VATP licensing governance
- Stablecoin issuer licensing and control obligations
- Relevant stablecoin distribution expectations
- Crypto financial crime typology refresh
- Control-owner mapping for compliance and risk teams

## Limitations

This is a portfolio tracker, not legal advice. It uses a small curated sample dataset and should be validated against live regulator pages before operational use.
