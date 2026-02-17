import pandas as pd
import matplotlib.pyplot as plt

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
# IDENTIFICAR JUGADORES CLAVE
# =========================

best_overall = df.loc[df["Score"].idxmax()]
best_efficiency = df.loc[df["FG%"].idxmax()]
highest_volume = df.loc[df["FGA"].idxmax()]

subset = df[df["FGA"] > avg_fga]
worst_high_volume = subset.loc[subset["FG%"].idxmin()]

worst_overall = df.loc[df["Score"].idxmin()]

# =========================
# AGRUPAR CATEGORÍAS POR JUGADOR
# =========================

player_categories = {}

def add_category(player, category, color):
    name = player["Player"]

    if name not in player_categories:
        player_categories[name] = {
            "player": player,
            "categories": [],
            "color": color
        }

    player_categories[name]["categories"].append(category)

add_category(best_overall, "Best FG%-FGA overall", "green")
add_category(best_efficiency, "Most efficient", "blue")
add_category(highest_volume, "Highest volume", "orange")
add_category(worst_high_volume, "Least efficient high volume", "red")
add_category(worst_overall, "Worst FG%-FGA overall", "purple")

# =========================
# CREAR GRÁFICO
# =========================

plt.figure(figsize=(12,8))

# fondo jugadores
plt.scatter(df["FGA"], df["FG%"], color="gray", alpha=0.4)

# líneas cuadrantes
plt.axvline(avg_fga, linestyle="--", color="black")
plt.axhline(avg_fg, linestyle="--", color="black")

# cuadrantes coloreados
plt.fill_between([avg_fga, df["FGA"].max()], avg_fg, df["FG%"].max(),
                 color="green", alpha=0.1)

plt.fill_between([df["FGA"].min(), avg_fga], avg_fg, df["FG%"].max(),
                 color="blue", alpha=0.1)

plt.fill_between([avg_fga, df["FGA"].max()], df["FG%"].min(), avg_fg,
                 color="red", alpha=0.1)

plt.fill_between([df["FGA"].min(), avg_fga], df["FG%"].min(), avg_fg,
                 color="gray", alpha=0.1)

# =========================
# AÑADIR JUGADORES CLAVE CON TEXTO Y CATEGORÍA
# =========================

for name, info in player_categories.items():

    player = info["player"]
    categories = info["categories"]
    color = info["color"]

    category_text = " & ".join(categories)

    plt.scatter(
        player["FGA"],
        player["FG%"],
        color=color,
        s=160,
        edgecolor="black",
        zorder=3
    )

    plt.text(
        player["FGA"] + 0.3,
        player["FG%"],
        f"{name}\n({category_text})",
        fontsize=10,
        weight="bold",
        color=color
    )

# =========================
# LEYENDA CUADRANTES
# =========================

plt.scatter([], [], color="green", label="Elite scorers")
plt.scatter([], [], color="blue", label="Efficient, low volume")
plt.scatter([], [], color="red", label="High volume, inefficient")
plt.scatter([], [], color="gray", label="Low impact")

plt.legend(loc="upper right")

# =========================
# ETIQUETAS
# =========================

plt.xlabel("Field Goal Attempts per Game (FGA)")
plt.ylabel("Field Goal Percentage (FG%)")

plt.title("NBA Shooting Efficiency vs Volume — Quadrant Analysis")

plt.grid(alpha=0.2)

plt.tight_layout()

plt.show()

