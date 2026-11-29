# Project Structure

```
WildfireRiskSystem/
├── main.py
├── test_prediction.py
├── README.md
├── PROJECT_STRUCTURE.md
├── data/
│   ├── forestfires.csv
│   └── forestfires.names
├── models/
│   ├── train_model.ipynb
│   └── wildfire_model.joblib
├── src/
│   ├── region.py
│   ├── resource.py
│   ├── allocator.py
│   ├── prediction.py
│   └── simulation.py
└── gui/
    ├── dashboard.py
    ├── region_view.py
    ├── resource_view.py
    ├── allocation_view.py
    ├── prediction_view.py
    └── utils.py
```

## Layers

The code is split into three layers. Data flows one way: `gui/` calls `src/`, and `src/` uses `models/`. Nothing in `src/` imports from `gui/`.

```
gui/  ──►  src/  ──►  models/ + data/
(screens)  (logic)    (trained model)
```

## Root

| File | Purpose |
|---|---|
| `main.py` | Entry point. Creates the sample regions and resources, the allocator and the predictor, then launches the dashboard. Run with `python main.py`. |
| `test_prediction.py` | Quick check of the ML model: loads one row from the dataset and prints the predicted burned area. Run from the project root. |
| `README.md` | Overview, setup and how the scoring, allocation and model work. |

## `src/` — domain logic (no GUI code)

| File | Contents |
|---|---|
| `region.py` | `Region`: environment values (temperature, humidity, wind, rainfall), input validation, risk score and level, and the stored ML prediction. |
| `resource.py` | `FireResource` base class and the `FireEngine`, `FirefightingTeam` and `Helicopter` subclasses. Handles assigning and releasing, capacity and risk-mitigation values. |
| `allocator.py` | `ResourceAllocator`: spreads available resources across regions in proportion to risk, and calculates a region's residual risk. |
| `prediction.py` | `RiskPredictor`: loads the saved model, checks the input features and returns predicted burned area in hectares. |
| `simulation.py` | `SimulationManager`: console-based demo helper. Not used by the GUI. |

## `gui/` — CustomTkinter interface

| File | Contents |
|---|---|
| `dashboard.py` | Main window: sidebar navigation, summary cards, risk chart and ML results panel. Its `refresh_dashboard()` is passed to the other windows as a callback so the dashboard updates after changes. |
| `region_view.py` | Popup to add regions and update their environment. |
| `resource_view.py` | Popup to add resources, assign them to regions, release one, or release all. |
| `allocation_view.py` | Popup that runs the allocator and shows the result. |
| `prediction_view.py` | Popup to run the ML prediction for a region and store the result. |
| `utils.py` | Small helper (`bring_to_front`) that keeps popups above the main window. |

## `models/`

| File | Contents |
|---|---|
| `train_model.ipynb` | Notebook that trains the Random Forest pipeline and saves it. Re-run it to regenerate the model. |
| `wildfire_model.joblib` | The saved, trained model loaded by `RiskPredictor`. |

## `data/`

| File | Contents |
|---|---|
| `forestfires.csv` | UCI Forest Fires dataset used for training. |
| `forestfires.names` | Dataset description and column definitions. |

## Where to make common changes

| I want to… | Edit |
|---|---|
| Change how risk is scored or the High/Medium/Low cut-offs | `Region.calculate_risk()` in `src/region.py` |
| Change how much each resource type offsets risk | `calculate_mitigation()` in `src/resource.py` |
| Change how resources are distributed | `ResourceAllocator.allocate()` in `src/allocator.py` |
| Add a new resource type | New subclass of `FireResource` in `src/resource.py`, plus an entry in the type menu in `gui/resource_view.py` |
| Change the dashboard chart or cards | `Dashboard.refresh_dashboard()` in `gui/dashboard.py` |
| Retrain or improve the model | `models/train_model.ipynb`, then re-save `wildfire_model.joblib` |

## Housekeeping

Add a `.gitignore` containing `__pycache__/` and `*.pyc` so compiled files stay out of the repository.
