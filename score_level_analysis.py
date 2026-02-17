import pandas as pd
import plotly.express as px

# =========================
# CARGAR DATOS
# =========================

df = pd.read_csv("data.csv")
df = df[df["FGA"] > 5]

# calcular Score
df["Score"] = df["FG%"] * df["FGA"]

# promedios
avg_fga = df["FGA"].mean()
avg_fg = df["FG%"].mean()

# =========================
# CREAR GRÁFICO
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

# líneas cuadrantes
fig.add_vline(x=avg_fga, line_dash="dash", line_color="black")
fig.add_hline(y=avg_fg, line_dash="dash", line_color="black")

# =========================
# EXPLICACIÓN DEL SCORE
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

# estética
fig.update_layout(
    template="plotly_white",
    width=900,
    height=700,
    coloraxis_colorbar=dict(title="Score level")
)

# mostrar y guardar
fig.show()
fig.write_html("interactive_final.html")
