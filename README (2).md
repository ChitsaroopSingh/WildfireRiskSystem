# Wildfire Risk Management System

A desktop application that scores wildfire risk for forest regions, allocates firefighting resources in proportion to that risk, and uses a machine-learning model to estimate burned area. It is built with an object-oriented design (Python, CustomTkinter) and a scikit-learn model trained on the UCI Forest Fires dataset.

## Features

- **Dashboard**: summary cards (total regions, high-risk regions, total and available resources), a risk chart, and a panel of ML prediction results.
- **Region management**: add regions and update their weather conditions. Risk is recalculated automatically.
- **Resource management**: add fire engines, firefighting teams and helicopters. Assign them to regions, release one, or release all.
- **Resource allocation**: distributes available resources across regions in proportion to risk.
- **Residual risk**: the dashboard chart shows each region's base risk next to its risk after assigned resources are taken into account.
- **Wildfire risk prediction**: a Random Forest model predicts burned area (hectares) from weather and fire-weather-index inputs.

## Getting started

**Requirements:** Python 3.10 or newer (developed on 3.12).

```bash
pip install customtkinter matplotlib pandas numpy scikit-learn joblib
python main.py
```

Run `python main.py` from the project root. The model file `models/wildfire_model.joblib` must be present. To check the model on its own:

```bash
python test_prediction.py
```

If you see a scikit-learn version warning when loading the model, re-run `models/train_model.ipynb` to regenerate `wildfire_model.joblib` with your installed version.

## How it works

### Risk score

Each region gets a score from 0 to 100 from four weather inputs:

| Factor | Max points | How it is scored |
|---|---|---|
| Temperature | 35 | 0 at 10 °C or below, full at 40 °C or above |
| Humidity | 30 | Lower humidity scores higher |
| Wind | 20 | Full at 20 or above |
| Rainfall | 15 | 0 at 10 or above, full at 0 |

The level is **High** at 70 or above, **Medium** at 40 to 69, and **Low** below 40. The score depends only on the environment, never on assigned resources.

### Resource allocation

Each free resource goes to the region with the highest `risk_score / (resources already held + 1)`. This is proportional (D'Hondt-style) allocation: riskier regions receive more resources, but no region is ignored. Resources assigned manually count towards a region's share, and resources that are already assigned are never moved.

### Residual risk

Each resource type offsets part of a region's risk: fire engine 10%, firefighting team 8%, helicopter 15%, capped at 60% in total. The chart's second bar shows `base risk × (1 − offset)`. These weights are tunable assumptions, not measured values.

### ML model

- **Data:** UCI Forest Fires (Montesinho Park, Portugal), `data/forestfires.csv`.
- **Model:** scikit-learn `Pipeline` with one-hot encoding for month and day, and a `RandomForestRegressor` (300 trees).
- **Target:** `log1p(area)`, converted back to hectares with `expm1` at prediction time.
- **Training:** see `models/train_model.ipynb`. Output is saved to `models/wildfire_model.joblib`.

**Limitation:** burned area in this dataset is heavily skewed and hard to predict. On the held-out split the model does not clearly beat a simple median baseline, so treat predictions as indicative only and do not use them for real decisions.

## Object-oriented design

- **Encapsulation:** `Region` exposes `risk_score` and `risk_level` as read-only properties and validates inputs.
- **Inheritance and polymorphism:** `FireEngine`, `FirefightingTeam` and `Helicopter` extend `FireResource` and override `calculate_capacity()` and `calculate_mitigation()`.
- **Separation of concerns:** domain logic lives in `src/`, the interface in `gui/`, and the model in `models/`.

See [PROJECT_STRUCTURE.md](PROJECT_STRUCTURE.md) for a file-by-file guide.

## Known limitations

- Data is held in memory only. Regions and resources reset when the app closes.
- Region and resource names must be unique, because lookups are by name.
- `src/simulation.py` is a console-based helper that the GUI does not use.

## Dataset credit

P. Cortez and A. Morais. *A Data Mining Approach to Predict Forest Fires using Meteorological Data.* UCI Machine Learning Repository, Forest Fires dataset.
