"""Streamlit dashboard for exploratory inflight Wi-Fi rating scenarios."""
import pandas as pd
import streamlit as st

from wifi_model import WIFI, load_data, fit_and_evaluate, simulate

st.set_page_config(page_title="Inflight Wi-Fi | Satisfaction Lab", layout="wide")


@st.cache_resource(show_spinner="Training survey models and evaluating held-out data...")
def initialize():
    train, test = load_data()
    model, metrics = fit_and_evaluate(train, test)
    return model, metrics, len(train), test


st.title("Inflight Wi-Fi | Customer Satisfaction Lab")
st.caption("Independent aviation product analytics portfolio | Logistic regression")
st.markdown(
    "Explore how changing recorded Wi-Fi ratings changes model-estimated satisfaction "
    "among comparable held-out passenger profiles. This is a retrospective scenario "
    "analysis, not a causal forecast of a connectivity upgrade."
)
try:
    model, metrics, train_count, test = initialize()
except (FileNotFoundError, ValueError) as exc:
    st.error(f"Unable to initialize the model: {exc}")
    st.stop()

st.sidebar.header("Customer segment")
segment = test.copy()
for column, label in [
    ("Class", "Cabin class"),
    ("Type of Travel", "Travel purpose"),
    ("Customer Type", "Customer type"),
]:
    options = sorted(test[column].dropna().unique().tolist())
    choices = st.sidebar.multiselect(label, options, default=options)
    segment = segment[segment[column].isin(choices)]

st.sidebar.header("Wi-Fi improvement scenario")
target = st.sidebar.select_slider("Target rating", options=[3, 4, 5], value=4)
low_only = st.sidebar.radio(
    "Passengers to update",
    ["Low ratings (1–2) only", "All ratings below target"],
) == "Low ratings (1–2) only"
st.sidebar.caption("Only eligible ratings are changed. All other survey features remain fixed.")

if segment.empty:
    st.warning("No matching passenger records. Select at least one value for each filter.")
    st.stop()
if len(segment) < 100:
    st.warning("Small segment: results may be unstable and should not guide decisions alone.")
if target == 5:
    st.warning(
        "Rating 5 has a near-deterministic relationship with satisfaction in the source "
        "training data. Its estimated effects are especially unreliable for real-world decisions."
    )

result = simulate(model, segment, target, low_only)
a, b, c, d = st.columns(4)
a.metric("Held-out passengers", f"{result['passengers']:,}")
b.metric("Ratings updated", f"{result['affected']:,}")
c.metric("Baseline model estimate", f"{result['baseline']:.2%}")
d.metric("Scenario model estimate", f"{result['scenario']:.2%}", f"{result['change_pp']:+.2f} pp")

st.caption(
    f"Observed satisfaction in the selected sample: {result['observed']:.2%}. "
    f"Modeled difference per 10,000 comparable profiles: "
    f"{result['difference_per_10000']:+,.0f}. This is not a projected customer count."
)

left, right = st.columns(2)
with left:
    st.subheader("Scenario comparison")
    rows = []
    for rating in (3, 4, 5):
        s = simulate(model, segment, rating, low_only)
        rows.append({
            "Target Wi-Fi rating": str(rating),
            "Baseline (%)": s["baseline"] * 100,
            "Scenario (%)": s["scenario"] * 100,
            "Change (pp)": s["change_pp"],
            "Ratings updated": s["affected"],
        })
    comparison = pd.DataFrame(rows).set_index("Target Wi-Fi rating")
    st.bar_chart(comparison[["Baseline (%)", "Scenario (%)"]], stack=False, y_label="Predicted satisfaction (%)")
    st.dataframe(comparison.round(2), use_container_width=True)
with right:
    st.subheader("Observed rating distribution")
    observed = segment.groupby(WIFI)["satisfied"].agg(
        Passengers="size", Observed_satisfaction="mean"
    ).reindex(range(1, 6))
    observed["Passengers"] = observed["Passengers"].fillna(0).astype(int)
    observed["Observed satisfaction (%)"] = observed.pop("Observed_satisfaction") * 100
    st.bar_chart(observed["Passengers"])
    st.dataframe(observed.round(2), use_container_width=True)
    target_support = int(observed.loc[target, "Passengers"])
    if target_support < 30:
        st.warning("Fewer than 30 observed profiles at the target rating in this segment.")

with st.expander("Model validation and methodology", expanded=True):
    st.write(f"Training sample: {train_count:,} | Held-out applicable sample: {len(test):,}")
    st.dataframe(metrics.set_index("Model").round(4), use_container_width=True)
    st.markdown(
        "- Same feature encoding and regularized logistic regression as the analysis notebook.\n"
        "- Training and test passenger IDs are checked for overlap.\n"
        "- Accuracy and ROC-AUC assess classification; log loss and Brier score assess probability error. "
        "These scores alone do not establish calibration for every segment.\n"
        "- The scenario averages predicted probabilities before and after a rating change "
        "over the same passenger profiles. No other recorded variables are changed.\n"
        "- The model uses post-flight survey ratings, not prospective information. "
        "Segment differences do not establish interactions or causal sensitivity."
    )

st.info(
    "Decision support only: the Kaggle sample is not confirmed to represent American Airlines. "
    "The unusually strong association at rating 5 may reflect survey construction or separation. "
    "Actual impact requires randomized or otherwise credible causal evaluation and operational connectivity data."
)
