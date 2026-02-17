# NBA Shooting Efficiency vs Volume Analysis (2025–26 Season)

This project analyzes NBA players' shooting efficiency and shot volume using Python, using real data from the 2025–26 NBA regular season up to the All-Star break.

The objective is to identify key players based on their scoring efficiency, shooting volume, and overall scoring impact using data visualization and a custom scoring metric.

---

## Dataset

The dataset (`data.csv`) contains player statistics from the 2025–26 NBA regular season up to the All-Star break.

Source: Basketball Reference

Relevant columns include:

- Player — Player name  
- Team — Team abbreviation  
- FGA — Field Goal Attempts per Game  
- FG% — Field Goal Percentage  
- PTS — Points per Game  
- FTA — Free Throw Attempts per Game  
- MP — Minutes per Game  

To ensure meaningful comparisons, the analysis focuses on players with more than 5 field goal attempts per game.

---

## Key Metric: Score Level

This project introduces a custom metric called **Score**, defined as:

Score = FG% × FGA

This metric combines two key scoring factors:

- Shooting efficiency (FG%)
- Shooting volume (FGA)

This allows identification of players who are both efficient and heavily involved in scoring.

A higher Score indicates a more impactful scorer.

---

## Project Structure

nba-shooting-efficiency-analysis/
│
├── data.csv
├── score_level_analysis.py
├── key_players_analysis.py
└── README.md

---

## score_level_analysis.py — Interactive Visualization

This script generates an interactive scatter plot using Plotly.

Features:

- Each point represents an NBA player  
- X-axis: Field Goal Attempts per Game (FGA)  
- Y-axis: Field Goal Percentage (FG%)  
- Color scale represents the Score level  
- Hover functionality shows detailed player statistics  
- Includes an explanation of the Score metric  

This visualization helps identify scoring efficiency patterns across the league.

Run with:

    py score_level_analysis.py

---

## key_players_analysis.py — Quadrant Analysis

This script generates a professional quadrant-based visualization using Matplotlib.

Players are divided into four categories based on league averages:

- Elite scorers  
  High efficiency and high volume  

- Efficient, low-volume players  
  High efficiency but lower shooting volume  

- High-volume inefficient players  
  High volume but lower efficiency  

- Low-impact scorers  
  Lower efficiency and lower volume  

The script automatically identifies and labels key players, including:

- Best overall scorer (highest Score)  
- Most efficient shooter  
- Highest volume shooter  
- Least efficient high-volume shooter  
- Worst overall scorer  

Run with:

    py key_players_analysis.py

---

## Technologies Used

- Python  
- pandas  
- matplotlib  
- plotly  

---

## Purpose of the Project

This project was created as a first sports analytics project to:

- Practice analyzing real NBA data  
- Learn data visualization techniques  
- Explore scoring efficiency metrics  
- Build a portfolio project for future work in data science and sports analytics  

---

## Season Analyzed

NBA 2025–26 Regular Season  
Data includes games played up to the All-Star break.

---

## Future Improvements

Possible next steps include:

- Using True Shooting Percentage (TS%)  
- Comparing multiple seasons  
- Creating player similarity analysis  
- Building predictive performance models  

---

## Author

First sports analytics project using real NBA data.
