from pathlib import Path

import joblib
import numpy as np
import streamlit as st

MODEL_PATH = Path(__file__).with_name("carbon_model_real_70.pkl")


@st.cache_resource
def load_model():
    if not MODEL_PATH.exists():
        raise FileNotFoundError(
            f"Model artifact not found: {MODEL_PATH.name}. "
            "Place the reviewed model artifact beside app.py."
        )
    return joblib.load(MODEL_PATH)


st.set_page_config(
    page_title="Varia Carbon — Research Prototype",
    page_icon="🌱",
    layout="centered",
)

st.title("Varia Carbon")
st.caption("Research prototype · Soil organic carbon estimation")

st.warning(
    "Experimental model output only. This is not a laboratory measurement, "
    "a validated field estimate, MRV evidence, a carbon-credit assessment, "
    "or a recommendation for soil management. Do not use it for regulatory, "
    "financial, audit or other high-stakes decisions."
)

st.markdown(
    "This interface explores a legacy model that accepts environmental and "
    "geospatial predictors. Validation, data provenance and regional "
    "applicability are still being reviewed."
)

with st.form("soc_prediction"):
    st.subheader("Research inputs")
    col1, col2 = st.columns(2)

    with col1:
        ndvi = st.number_input(
            "NDVI",
            min_value=-1.0,
            max_value=1.0,
            value=0.60,
            step=0.01,
            help="Normalized Difference Vegetation Index.",
        )
        precipitation = st.number_input(
            "Annual precipitation (mm/year)",
            min_value=0.0,
            value=600.0,
            step=10.0,
        )
        temperature = st.number_input(
            "Mean annual temperature (°C)",
            value=17.0,
            step=0.5,
        )

    with col2:
        elevation = st.number_input(
            "Elevation (m)",
            value=300.0,
            step=10.0,
        )
        clay = st.number_input(
            "Clay content (%)",
            min_value=0.0,
            max_value=100.0,
            value=25.0,
            step=1.0,
        )

    submitted = st.form_submit_button(
        "Run experimental estimate",
        use_container_width=True,
    )

if submitted:
    values = np.asarray(
        [[ndvi, precipitation, temperature, elevation, clay]],
        dtype=float,
    )

    if not np.isfinite(values).all():
        st.error("All inputs must be finite numeric values.")
    else:
        try:
            model = load_model()
            prediction = float(np.asarray(model.predict(values)).reshape(-1)[0])

            if not np.isfinite(prediction):
                raise ValueError("The model returned a non-finite value.")

            st.subheader("Model output")
            st.metric("Predicted SOC (%) — experimental", f"{prediction:.2f}")
            st.info(
                "This is a point prediction from the current model artifact. "
                "The interface does not calculate a validated uncertainty "
                "interval or determine whether the inputs are within the "
                "model's training domain."
            )
        except FileNotFoundError as exc:
            st.error(str(exc))
        except Exception as exc:
            st.error(f"Prediction could not be completed: {exc}")

st.divider()
st.caption(
    "Varia Studio · Internal research prototype · Independent and local "
    "ground-truth validation required before operational use."
)
