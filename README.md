# AutoWorth | Used Car Valuation Project

AutoWorth is a group software engineering project exploring used car prices. The repository includes exploratory analysis, data cleaning, a browser based car valuation and listings prototype, project presentations, and source datasets.

## Live application

[Open AutoWorth on Netlify](https://autoworth-21c47b.netlify.app)

## Project team

Class G1, Group 1: Tess Mullen, Karolina Abdrashitova, Pedro Aurelio Doretto Alencastre, Sam Jolie de Graaf, and Tyler Hattab.

## What is included

- `autoworth/`: AutoWorth valuation app, local Python server, SQLite-backed accounts, listings and messaging, EDA report, and model diagnostic.
- `explore_data.py`: summarizes the listings archive and creates four charts in `charts/`.
- `clean_data.py`: removes duplicate and out of scope listings, applies documented ranges and standardizes brand/model text. Saves `cars_clean.zip`.
- `charts/`: generated data exploration charts.
- `PLAN.md`: project goals, work plan and known limitations.
- [AutoWorth-Final-Presentation.pptx](AutoWorth-Final-Presentation.pptx): final project presentation.
- `AutoWorth_Group_Project_Presentation_v5.pptx` and `AutoWorth_Group_Project_Presentation_v6.pptx`: earlier presentation versions.
- `index.html`: redirects to the AutoWorth demo at `autoworth/index.html`.

## Run the AutoWorth app locally

Requirements: Python 3. The app uses only the Python standard library. From the repository root:

```bash
cd autoworth
python3 autoworth_server.py
```

Then open http://127.0.0.1:8765 in your browser. The server creates a local `autoworth.sqlite3` database for app accounts, listings and messages. The database is local to the machine and is excluded from Git.

The app offers an interactive estimate based on comparable cars in `car_price_dataset_recovered.csv`, an explanation assistant, buyer and seller accounts, car listings, and buyer-to-seller messages. The public GitHub Pages version hosts the static valuation page; accounts, listings, and messages require the local Python server. Email addresses are format checked but not verified; the app does not send email. Use demo details only, not real passwords or sensitive personal information.

## Data files

This repository contains distinct datasets for different project purposes:

### Listings archive used by the analysis scripts

`vehicles_github_ready.zip` contains the `vehicles_compact.csv` listing data read by `explore_data.py` and `clean_data.py`. To run either script, start in the repository root. Install the packages needed for that script:

```bash
python3 -m pip install -r requirements.txt
python3 explore_data.py
python3 clean_data.py
python3 train_models.py
```

`explore_data.py` requires pandas and matplotlib; `clean_data.py` requires pandas. The cleaned output is `cars_clean.zip`, and the exploration charts are saved under `charts/`.

### Recovered project dataset

`car_price_dataset_recovered.csv` is the 50,000-row, 11-column dataset currently embedded in the AutoWorth valuation app. It has price in USD and mileage in miles. The file has no documented collection date. It is separate from the listings archive used by the two root analysis scripts above.

### Kaggle Car Price Prediction dataset

[`car_price_prediction.csv`](car_price_prediction.csv) is the 2,500-row, 10-column dataset added from [Ali Hussain's Car Price Prediction Dataset on Kaggle](https://www.kaggle.com/datasets/aliiihussain/car-price-prediction). Its fields are Car ID, Brand, Year, Engine Size, Fuel Type, Transmission, Mileage, Condition, Price, and Model. It is a separate dataset and is not used by the current AutoWorth estimator.

Dataset attribution: Ali Hussain, Kaggle. Kaggle lists the dataset's license as World Bank Dataset Terms of Use; review the dataset page and terms before reusing or redistributing it.

## Limitations and data notes

- The estimator uses asking/listing prices, which may differ from final sale prices. Its estimates are indicative, not appraisals or guarantees.
- The root cleaning script filters listings to US records, prices from $1,000 to $150,000, model years 2000–2027, and mileage from 0 to 500,000 miles. Those are project cleaning choices and may exclude unusual but valid cars.
- The Kaggle CSV is independent of the listings archive and is not the active estimator dataset.
- AutoWorth is a local prototype. Accounts and messages are stored locally; there is no email verification.
-  Mileage units are uncertain. The EDA report labels mileage in km, while car_price_dataset_recovered.csv calls the same values "miles". The true unit is probably km.
- The recovered dataset looks synthetic: car age and mileage are perfectly correlated (+1.00), which real listings never are. This is part of why model scores are so high, so treat them as results within this dataset, not real-world accuracy.
- The EDA report (R² 0.987, average error $1,060) and the model diagnostic (R² 0.973, average error $1,493) used different test samples, which is why their numbers differ.
- The EDA report was run on an earlier 25-column car_price_dataset.csv that is not in this repository.
- Prices are assumed to be USD. The EDA found cities from several countries and no currency column.

## Project documents

See [the project plan](PLAN.md), [the AutoWorth app guide](autoworth/README.md), the [EDA report](autoworth/car_eda_report.html), and the [current dataset and model diagnostic](autoworth/model_diagnostics.html).
