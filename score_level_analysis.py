import pandas as pd
import plotly.express as px

# =========================
# LOAD DATASET
# =========================

df = pd.read_csv("data.csv")
df = df[df["FGA"] > 5]

# calculate scoring metric (Score = FG% × FGA)
df["Score"] = df["FG%"] * df["FGA"]

# calculate league averages for FGA and FG%
avg_fga = df["FGA"].mean()
avg_fg = df["FG%"].mean()

# =========================
# CREATE CHART
# =========================

fig = px.scatter(
    df,
    x="FGA",
    y="FG%",
    color="Score",
    color_continuous_scale="Viridis",
    hover_name="Player",
    hover_data=["Team", "PTS", "FGA", "FG%", "Score"],
    title="NBA Shooting Efficiency vs Volume"
)

# quadrant reference lines
fig.add_vline(x=avg_fga, line_dash="dash", line_color="black")
fig.add_hline(y=avg_fg, line_dash="dash", line_color="black")

# =========================
# SCORE EXPLANATION
# =========================

fig.add_annotation(
    x=0.01,
    y=0.01,
    xref="paper",
    yref="paper",
    text=(
        "<b>Score explanation:</b><br>"
        "Score = FG% × FGA<br>"
        "Measures scoring value by combining efficiency and volume.<br>"
        "Higher Score = more efficient scorer with high shooting volume."
    ),
    showarrow=False,
    align="left",
    bgcolor="white",
    bordercolor="black",
    borderwidth=1
)

# chart aesthetics
fig.update_layout(
    template="plotly_white",
    width=900,
    height=700,
    coloraxis_colorbar=dict(title="Score level")
)

# show
fig.show()
