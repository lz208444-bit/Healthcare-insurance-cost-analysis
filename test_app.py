"""Dashboard checks. Run with: python test_app.py"""
from pathlib import Path

import pandas as pd
from streamlit.testing.v1 import AppTest

FOLDER = Path(__file__).parent
df = pd.read_csv(FOLDER / "data" / "cleaned" / "insurance_cleaned.csv")


def run_app():
    app = AppTest.from_file(str(FOLDER / "app.py"), default_timeout=30).run()
    assert not app.exception
    return app


def check_metrics(app, expected):
    """Compare the headline figures with a separate calculation."""
    charges = expected["charges"]
    values = [len(charges), charges.median(), charges.mean(), charges.max()]
    assert [m.value for m in app.metric] == [f"{v:,.0f}" for v in values]
    assert len(app.get("plotly_chart")) == 6


def test_default_view():
    check_metrics(run_app(), df)


def keep_only(app, label, option):
    """Untick everything in one dropdown, then tick a single option."""
    app.checkbox(key=f"{label}_all").uncheck().run()
    app.checkbox(key=f"{label}_{option}").check().run()


def chart_specs(app):
    return [chart.proto.spec for chart in app.get("plotly_chart")]


def test_each_filter():
    for label, option, column, value in [
            ("Age group", "18-30", "age_group", "18-30"),
            ("Smoking status", "Smoker", "smoker", "yes"),
            ("Region", "southeast", "region", "southeast")]:
        app = run_app()
        keep_only(app, label, option)
        assert not app.exception
        check_metrics(app, df[df[column] == value])
        app.checkbox(key=f"{label}_all").check().run()
        check_metrics(app, df)


def test_combined_filters():
    app = run_app()
    keep_only(app, "Age group", "61-70")
    keep_only(app, "Smoking status", "Smoker")
    keep_only(app, "Region", "northwest")
    assert not app.exception
    check_metrics(app, df[(df["age_group"] == "61-70") & (df["smoker"] == "yes")
                          & (df["region"] == "northwest")])


def test_empty_selections():
    for label in ["Age group", "Smoking status", "Region"]:
        app = run_app()
        app.checkbox(key=f"{label}_all").uncheck().run()
        assert not app.exception
        assert len(app.warning) == 1 and len(app.metric) == 0


def test_all_filters_cleared():
    app = run_app()
    for label in ["Age group", "Smoking status", "Region"]:
        app.checkbox(key=f"{label}_all").uncheck().run()
    assert not app.exception
    assert len(app.warning) == 1 and len(app.metric) == 0


def test_filters_in_sidebar():
    assert len(run_app().sidebar.checkbox) == 14  # 11 options and 3 "Select all"


def test_mean_option():
    """Each switch changes only the charts in its own section."""
    for key, changed in [("age_measure", {3}), ("region_measure", {4, 5})]:
        app = run_app()
        before = chart_specs(app)
        app.radio(key=key).set_value("mean").run()
        assert not app.exception
        after = chart_specs(app)
        assert {i for i in range(6) if before[i] != after[i]} == changed
        assert all("Mean charges by" in after[i] for i in changed)


def test_narrative_figures():
    """Recalculate every figure quoted in the management summary."""
    text = " ".join(m.value for m in run_app().markdown)
    charges = df["charges"]
    smoker = df.groupby("smoker")["charges"].median()
    age = df.groupby("age_group")["charges"].median()
    region = df.groupby("region")["charges"].median()
    region_mean = df.groupby("region")["charges"].mean()
    both = df.pivot_table(index="region", columns="smoker", values="charges",
                          aggfunc="median")
    by_age = df.pivot_table(index="age_group", columns="smoker", values="charges",
                            aggfunc="median")
    for value in [smoker["yes"], smoker["no"], age["18-30"], age["61-70"],
                  region["southwest"], region["northeast"], region_mean["southeast"],
                  region_mean["southwest"], both.loc["northwest", "yes"],
                  both.loc["southeast", "yes"], charges.mean(), charges.median()]:
        assert f"{value:,.0f}" in text, value
    assert round(smoker["yes"] / smoker["no"], 1) == 4.7
    assert round((df["smoker"] == "yes").mean() * 100) == 20
    assert region.idxmin() == "southwest" and region.idxmax() == "northeast"
    assert region_mean.idxmin() == "southwest" and region_mean.idxmax() == "southeast"
    assert round((region.max() / region.min() - 1) * 100) == 14
    assert round((region_mean.max() / region_mean.min() - 1) * 100) == 19
    assert both["yes"].idxmin() == "northwest" and both["yes"].idxmax() == "southeast"
    assert both["yes"].max() / both["yes"].min() > both["no"].max() / both["no"].min()
    assert (by_age["yes"] > by_age["no"]).all()


if __name__ == "__main__":
    for name, test in list(globals().items()):
        if name.startswith("test_"):
            test()
            print("PASS", name)
