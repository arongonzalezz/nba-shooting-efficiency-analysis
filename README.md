# NBA Shooting Efficiency vs Volume Analysis (2025–26 Season)

This project analyzes NBA players' shooting efficiency and shooting volume using Python, based on real data from the 2025–26 NBA regular season up to the All-Star break.

The analysis focuses on identifying impactful scorers by combining shooting efficiency and shot volume into a single metric.

---

## Dataset

The dataset (`data.csv`) contains player statistics from the 2025–26 NBA regular season up to the All-Star break.

Source: Basketball Reference  
https://www.basketball-reference.com/leagues/NBA_2026_per_game.html

Relevant columns used in this project include:

- Player — player name  
- Team — team abbreviation  
- FGA — field goal attempts per game  
- FG% — field goal percentage  
- PTS — points per game  

For the analysis, only players with more than **5 field goal attempts per game** are considered to ensure meaningful comparisons.

---

## Key Metric: Score Level

This project introduces a custom metric called **Score**, defined as:

Score = FG% × FGA

This metric combines:

- Shooting efficiency (FG%)
- Shooting volume (FGA)

The goal is to highlight players who maintain strong efficiency while taking a large number of shots.

A higher Score indicates a player who scores efficiently with significant offensive involvement.

---

## Visualization

The script generates an **interactive scatter plot** using Plotly.

Each point represents an NBA player:

- **X-axis:** Field Goal Attempts per Game (FGA)  
- **Y-axis:** Field Goal Percentage (FG%)  
- **Color scale:** Score level  

Features of the visualization:

- Interactive hover showing player statistics
- Color scale representing scoring impact
- Quadrant lines representing league averages

This allows quick identification of players who combine high efficiency with high shot volume.

---

## Quadrant Reference Lines

The chart includes two dashed reference lines representing league averages:

- **Vertical line:** average Field Goal Attempts per Game (FGA)
- **Horizontal line:** average Field Goal Percentage (FG%)

These lines divide the chart into four conceptual areas:

- **Top right:** high efficiency, high volume  
- **Top left:** high efficiency, lower volume  
- **Bottom right:** lower efficiency, high volume  
- **Bottom left:** lower efficiency, lower volume  

While the main metric used in the analysis is the **Score (FG% × FGA)**, these reference lines help visually interpret how players compare to league averages in both efficiency and shot volume.

---

## How to Run

Install the required libraries:

```bash
pip install pandas plotly
```

Run the script:

```bash
py score_level_analysis.py
```

The script will generate an interactive visualization in your browser.

---

## Technologies Used

- Python
- pandas
- plotly

---

## Season Analyzed

NBA 2025–26 Regular Season  
Data includes games played up to the **All-Star break**.

---

## Purpose of the Project

This project was created as a first sports analytics project to:

- Practice analyzing real NBA data
- Learn data visualization with Python
- Explore scoring efficiency metrics
- Build a sports analytics portfolio project

---

## Author

Aron González

Sports analytics and artificial intelligence student
