# Sprint 7 — Vehicle Ads Web Dashboard

Interactive Streamlit dashboard for exploring used-vehicle sale ads with Plotly charts.

## What this app does

- **Data viewer** with an optional filter for manufacturers that have fewer than 1,000 ads
- Stacked chart of **vehicle types by manufacturer**
- Histogram of **condition vs model year**
- Side-by-side **price distribution** comparison between two manufacturers (with optional normalization)
- Optional **price vs odometer** scatter plot (evaluation requirement)

Exploratory analysis lives in `notebooks/EDA.ipynb`.

## Project structure

```text
.
├── app.py                 # Streamlit web application
├── vehicles_us.csv        # Vehicle ads dataset
├── requirements.txt       # Python dependencies
├── notebooks/
│   └── EDA.ipynb          # Exploratory data analysis
└── README.md
```

## Local setup

```bash
python -m venv vehicles_env
source vehicles_env/bin/activate   # Windows: vehicles_env\Scripts\activate
pip install -r requirements.txt
streamlit run app.py
```

## Deployed app (Render)

After deploying on Render, replace this placeholder with your live URL:

**Live app:** `https://<APP_NAME>.onrender.com/`

### Render settings

- **Build Command:** `pip install --upgrade pip && pip install -r requirements.txt`
- **Start Command:** `streamlit run app.py`

## Dataset

Source: [vehicles_us.csv](https://practicum-content.s3.us-west-1.amazonaws.com/new-markets/Data_sprint_4_Refactored/vehicles_us.csv)
