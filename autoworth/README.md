# AutoWorth

AutoWorth is a car valuation and listings app. It uses the supplied car listings to estimate prices and lets sellers post cars and registered buyers contact them.

## Live application

[Open AutoWorth on Netlify](https://autoworth-21c47b.netlify.app)

## Run locally

Requirements: Python 3. The app uses only Python's standard library.

```bash
cd autoworth
python3 autoworth_server.py
```

Open <http://127.0.0.1:8765>. The server creates `autoworth.sqlite3` in this folder for accounts, listings, and messages. SQLite files are ignored by Git.

## Included

- Interactive price estimate based on similar records from the 50,000-row `../car_price_dataset_recovered.csv` dataset, embedded in the page for static use.
- Explainable price assistant compares a proposed asking price with the estimate range; it uses browser-side rules, not a connected generative AI service.
- Seller and buyer accounts. Email format is checked, but email is not verified.
- Car listings with make/model, year, mileage, condition, fuel, transmission, price, location, description, and contact details.
- Buyer-to-seller messages and seller inbox.
- [Earlier EDA report](car_eda_report.html).
- [Current dataset and model diagnostic](model_diagnostics.html).

## Data notice

The active estimator embeds the recovered dataset in `index.html` and `car_valuation.html`, so it works on GitHub Pages without a data service. The source CSV is also available at the repository root as `car_price_dataset_recovered.csv`. Confirm that the data may be shared before distributing the public repository.

GitHub Pages hosts the static valuation page only. The marketplace requires the Python server. AutoWorth is a local prototype. It binds to `127.0.0.1`; accounts and messages are local to this machine. Passwords are stored as salted PBKDF2 hashes. Do not use real account passwords or sensitive personal information in a demo. The app does not send email or verify mailbox ownership.
