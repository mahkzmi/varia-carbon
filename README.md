# Varia Carbon — Research Prototype

Varia Carbon is an experimental machine-learning workflow for exploring soil organic carbon (SOC) estimation from environmental and geospatial predictors.

**Current status:** research prototype. Validation, data provenance and deployment parity require a reproducible rebuild. This repository does not establish MRV readiness, carbon-credit eligibility, regulatory compliance or field-scale accuracy.

## Intended research inputs

The legacy model interface uses five predictors:

- NDVI
- Annual precipitation (mm/year)
- Mean annual temperature (°C)
- Elevation (m)
- Clay content (%)

The FastAPI endpoint returns a model estimate labelled as SOC percentage. Confirm target definition, units, preprocessing and applicability domain before interpreting any output.

## Evidence status

Historical repository notes reported the following results: test R² = 0.786, MAE = 0.80 and RMSE = 1.02 (SOC percentage units), with 5-fold cross-validation R² = 0.827 ± 0.071. These figures are **legacy, unverified claims** in this repository. They must not be used in marketing, proposals or customer decisions until the exact dataset release, target variable, preprocessing, split strategy, training code and model artifact are reproduced.

No independent spatial validation, local ground-truth validation, uncertainty calibration or MRV assessment is established by these figures.

## Important limitations

- A model estimate is not a laboratory measurement.
- Performance on one dataset does not establish performance in a new region, soil group, season or spatial resolution.
- Random train/test splits may overstate generalisation when spatially correlated observations are present.
- The current inference interface returns a point estimate only; it does not provide a validated uncertainty interval or applicability-domain warning.
- The application must not be used for carbon-credit issuance, MRV, audit, regulatory reporting or high-stakes soil-management decisions.
- No cost-saving, hectare-scale, carbon-credit or production-readiness claim is made.

## Local setup

Python 3.9+ is required.

```bash
git clone https://github.com/mahkzmi/varia-carbon.git
cd varia-carbon
python -m venv .venv
# Activate the virtual environment for your operating system
pip install -r requirements.txt
```

The model artifact `carbon_model_real_70.pkl` must be present in the repository root. Treat serialized model files as trusted build artifacts only; do not load untrusted pickle files.

Run the API:

```bash
uvicorn api:app --host 127.0.0.1 --port 8000
```

Run the Streamlit interface:

```bash
streamlit run app.py
```

## Validation work required before any operational claim

1. Identify and cite the exact source dataset release and SOC target field.
2. Reproduce sample filtering, units and feature transformations.
3. Audit missing values, duplicates and spatial clustering.
4. Use spatially separated evaluation where appropriate; document the split.
5. Compare against a simple baseline.
6. Report R², MAE and RMSE with units and sample counts.
7. Analyse residuals by region, soil group and target range.
8. Quantify uncertainty and define extrapolation limits.
9. Hash and match the evaluated model artifact to the deployed artifact.
10. Validate against independent local ground-truth samples.

## Project structure

- `api.py` — legacy FastAPI prediction endpoint
- `app.py` — Streamlit research interface
- `carbon_model_real_70.pkl` — serialized model artifact (if available)
- `requirements.txt` — Python dependencies
- `Dockerfile` / `docker-compose.yml` — container configuration

## Safe description

Varia Carbon is a research prototype exploring SOC estimation from environmental and geospatial predictors. Its validation protocol and data provenance are being rebuilt. It is not currently offered for MRV, carbon-credit issuance or audit decisions.
