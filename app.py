"""Streamlit dashboard for the Healthcare Insurance Cost Analysis."""
from pathlib import Path

import pandas as pd
import plotly.express as px
import streamlit as st

DATA_FILE = Path(__file__).parent / "data" / "cleaned" / "insurance_cleaned.csv"
AGE_ORDER = ["18-30", "31-40", "41-50", "51-60", "61-70"]
REGION_ORDER = ["northeast", "northwest", "southeast", "southwest"]
SMOKER_ORDER = ["Non-smoker", "Smoker"]
SMOKER_COLOURS = {"Non-smoker": "#1f77b4", "Smoker": "#ff7f0e"}  # Tableau
HISTOGRAM_COLOUR = "#499894"  # Tableau teal
BAR_COLOURS = {
    # Light to dark teal, because age groups have an order
    "age_group": dict(zip(AGE_ORDER, ["#A3D3CF", "#76B7B2", "#499894", "#33766F", "#1F544F"])),
    "region": dict.fromkeys(REGION_ORDER, "#D4B04C"),  # soft gold
}
SMALL_GROUP = 30
LABELS = {"charges": "Recorded charges", "age": "Age", "smoker": "Smoking status",
          "region": "Region", "age_group": "Age group", "count": "Customers"}
ORDERS = {"smoker": SMOKER_ORDER, "age_group": AGE_ORDER, "region": REGION_ORDER}

# Written with AI help; test_app.py checks these figures against the data.
NARRATIVE = """
**Smoking status shows the clearest difference in recorded charges.** The median
charge is 34,456 for smokers and 7,345 for non-smokers, about 4.7 times higher.
Smokers are about 20% of the customers in the data.

**Charges also tend to rise with age.** The median goes from 3,393 in the 18-30
group to 14,395 in the 61-70 group, and smokers are higher in every age group.

**Charges also differ by region, though less than by smoking status or age.** The
northeast has the highest median (10,058), about 14% above the southwest, which has the
lowest (8,799). The southeast has the highest mean (14,735), about 19% above the
southwest (12,347). The regional gap is widest among smokers, where medians run from
27,489 (northwest) to 37,484 (southeast).

**What this means for planning:** look at smoking status and age together before
comparing regions, and use medians alongside averages, because a few very high
charges pull the average up (mean 13,270, median 9,382).
"""


@st.cache_data
def load_data(path):
    """Load the cleaned data and give smoking status readable labels."""
    data = pd.read_csv(path)
    data["smoker"] = data["smoker"].map({"no": "Non-smoker", "yes": "Smoker"})
    return data


def summarise(data, columns):
    """Return group size, mean, median and spread of charges by group."""
    summary = data.groupby(columns)["charges"].agg(["count", "mean", "median", "std"])
    return summary.reset_index()


def show_chart(fig):
    """Apply shared styling and display a chart."""
    fig.update_layout(legend_title_text="", margin=dict(t=50, b=10))
    st.plotly_chart(fig, key=fig.layout.title.text)


def bar_chart(data, x, measure):
    """Bar chart of median or mean charges by group."""
    fig = px.bar(summarise(data, [x]), x=x, y=measure, text_auto=",.0f",
                 title=f"{measure.title()} charges by {LABELS[x].lower()}",
                 category_orders=ORDERS, hover_data={"count": True},
                 color=x, color_discrete_map=BAR_COLOURS[x],
                 labels={**LABELS, measure: f"{measure.title()} charges"})
    fig.update_traces(textposition="outside", cliponaxis=False, showlegend=False)
    show_chart(fig)


def region_heatmap(data, measure):
    """Heatmap of median or mean charges by region and smoking status."""
    table = data.pivot_table(index="region", columns="smoker", values="charges",
                             aggfunc=measure)
    fig = px.imshow(table, text_auto=",.0f", aspect="auto",
                    title=f"{measure.title()} charges by region and smoking status",
                    color_continuous_scale=["#f0f0f0", "#4E79A7"],
                    labels={"x": "Smoking status", "y": "Region",
                            "color": f"{measure.title()} charges"})
    fig.update_traces(xgap=2, ygap=2)
    show_chart(fig)


def checkbox_filter(label, options):
    """Dropdown of checkboxes. Returns the ticked options."""
    state = st.session_state
    all_key = f"{label}_all"
    keys = {option: f"{label}_{option}" for option in options}
    for key in keys.values():
        state.setdefault(key, True)
    chosen = [option for option, key in keys.items() if state[key]]
    state[all_key] = len(chosen) == len(options)

    def tick_all():
        for key in keys.values():
            state[key] = state[all_key]

    summary = "All" if state[all_key] else ", ".join(chosen) or "None"
    with st.popover(f"{label}: {summary}", key=f"{label}_menu", width="stretch"):
        st.checkbox("Select all", key=all_key, on_change=tick_all)
        for option, key in keys.items():
            st.checkbox(option, key=key)
    return chosen


def measure_toggle(key):
    """Median or mean switch, placed next to the charts it changes."""
    return st.radio("Show charges as", ["median", "mean"], key=key,
                    format_func=str.title, horizontal=True)


def show_table(data, columns, label="See the figures and group sizes"):
    """Show the figures and group sizes behind a chart."""
    with st.expander(label):
        summary = summarise(data, columns)
        table = summary.rename(columns={
            **LABELS, "mean": "Mean", "median": "Median", "std": "Standard deviation"})
        st.dataframe(table.style.format(
            "{:,.0f}", subset=["Mean", "Median", "Standard deviation"], na_rep="-"),
            hide_index=True)
        if (summary["count"] < SMALL_GROUP).any():
            st.caption(f"Treat groups with fewer than {SMALL_GROUP} customers with caution.")


st.set_page_config(page_title="Healthcare Insurance Cost Analysis", layout="wide")
st.title("Healthcare Insurance Cost Analysis")
st.write("How recorded medical insurance charges vary by smoking status, age and region.")

try:
    df = load_data(DATA_FILE)
except FileNotFoundError:
    st.error("The cleaned data was not found. Run notebooks/analysis.ipynb to create it.")
    st.stop()

st.header("Summary for managers")
st.markdown(NARRATIVE)
st.caption("Based on all 1,338 records, so it does not change with the filters below. "
           "Drafted with an AI assistant (Claude) and checked against the analysis.")

st.header("Explore the data")
st.write("Use the filters in the sidebar to change the figures and charts below.")
with st.sidebar:
    st.header("Filters")
    ages = checkbox_filter("Age group", AGE_ORDER)
    smokers = checkbox_filter("Smoking status", SMOKER_ORDER)
    regions = checkbox_filter("Region", REGION_ORDER)

filtered = df[df["age_group"].isin(ages) & df["smoker"].isin(smokers)
              & df["region"].isin(regions)]
if filtered.empty:
    st.warning("No customers match these filters. Choose at least one option in each.")
    st.stop()

metrics = {"Customers": len(filtered),
           "Median charge": filtered["charges"].median(),
           "Mean charge": filtered["charges"].mean(),
           "Highest charge": filtered["charges"].max()}
for col, (label, value) in zip(st.columns(4), metrics.items()):
    col.metric(label, f"{value:,.0f}")

show_chart(px.histogram(filtered, x="charges", nbins=40, title="Distribution of charges",
                        labels=LABELS, color_discrete_sequence=[HISTOGRAM_COLOUR])
           .update_yaxes(title="Customers").update_traces(marker_line_width=1,
                                                          marker_line_color="white"))
st.write("Across all customers, most charges are fairly low and a small number are very "
         "high. This is why the median is a better guide to a typical customer.")

st.subheader("1. Do smokers have higher recorded charges than non-smokers?")
show_chart(px.box(filtered, x="smoker", y="charges", color="smoker",
                  title="Charges by smoking status", labels=LABELS,
                  color_discrete_map=SMOKER_COLOURS, category_orders=ORDERS)
           .update_layout(showlegend=False))
st.write("**Across all customers: yes.** Smokers have much higher and more varied "
         "charges, so their costs are harder to budget for.")
show_table(filtered, ["smoker"])

st.subheader("2. Is there a relationship between age and charges?")
left, right = st.columns(2)
with left:
    show_chart(px.scatter(filtered, x="age", y="charges", color="smoker", opacity=0.6,
                          title="Charges vs age", labels=LABELS,
                          color_discrete_map=SMOKER_COLOURS, category_orders=ORDERS))
with right:
    bar_chart(filtered, "age_group", measure_toggle("age_measure"))
st.write("**Across all customers: yes.** Charges tend to rise with age for both smokers "
         "and non-smokers, so age and smoking status are best read together.")
show_table(filtered, ["age_group"])

st.subheader("3. How do charges differ across regions?")
region_measure = measure_toggle("region_measure")
left, right = st.columns(2)
with left:
    bar_chart(filtered, "region", region_measure)
with right:
    region_heatmap(filtered, region_measure)
st.write("**Across all customers: there is a difference, but it is smaller than for "
         "smoking status or age.** The northeast has the highest median and the southwest "
         "the lowest, while the southeast has the highest mean because of its very high "
         "charges. Among smokers, the southeast and southwest are clearly higher than the "
         "two northern regions, so these are the areas to investigate first.")
show_table(filtered, ["region"])
show_table(filtered, ["region", "smoker"],
           "See the figures and group sizes by smoking status")

st.divider()
st.markdown("""
**Please read with care**
- These findings show associations. They do not prove that smoking, age or region causes
  higher charges.
- The data has no diagnoses, treatments or claim dates, so it cannot explain why charges differ.
- Charges are recorded medical charges, not premiums. The data file does not state the currency.
- The findings should not be used to make decisions about individual customers.

Source: [Healthcare Insurance dataset, Kaggle](https://www.kaggle.com/datasets/willianoliveiragibin/healthcare-insurance)
""")
