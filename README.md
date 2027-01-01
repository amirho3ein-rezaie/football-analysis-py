# ⚽ Football Analysis

**A data analysis project for exploring football leagues, teams, match
results, and seasonal performance.**

[![Python](https://img.shields.io/badge/Python-3.12-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![Pandas](https://img.shields.io/badge/Pandas-2.2.3-150458?logo=pandas&logoColor=white)](https://pandas.pydata.org/)
[![NumPy](https://img.shields.io/badge/NumPy-1.26.4-013243?logo=numpy&logoColor=white)](https://numpy.org/)
[![Matplotlib](https://img.shields.io/badge/Matplotlib-3.9.4-11557C)](https://matplotlib.org/)
[![Status](https://img.shields.io/badge/Status-Under%20Development-orange)]()

------------------------------------------------------------------------

## 📌 About the Project

**Football Analysis with Python** is a data analysis project built to
explore and extract insights from a football dataset containing match
information from **71 leagues**. Using Python and libraries such as
**Pandas** and **NumPy**, the project processes match data and provides
statistical analysis of leagues, teams, home and away performance, goal
patterns, and changes across seasons. The project is designed around a
menu-driven terminal interface, with **data visualization using
Matplotlib** planned as a next development step. It is a practical
project for exploring **football analytics, data analysis, data
manipulation, descriptive statistics, and Python programming**.

---

## ✨ Project Features

<table>
  <thead>
    <tr>
      <th align="left">Feature</th>
      <th align="left">Description</th>
      <th align="center">Status</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>League Analysis</strong></td>
      <td>Explore league-level results and compare goal statistics.</td>
      <td align="center">✅ Available</td>
    </tr>
    <tr>
      <td><strong>Team Analysis</strong></td>
      <td>Examine team results, performance metrics, and comparisons.</td>
      <td align="center">✅ Available</td>
    </tr>
    <tr>
      <td><strong>Home &amp; Away Analysis</strong></td>
      <td>Compare home and away results and rankings.</td>
      <td align="center">✅ Available</td>
    </tr>
    <tr>
      <td><strong>Goal Statistics</strong></td>
      <td>Explore goal distributions and identify high-scoring matches.</td>
      <td align="center">✅ Available</td>
    </tr>
    <tr>
      <td><strong>Season Comparison</strong></td>
      <td>Track team performance and ranking changes across seasons.</td>
      <td align="center">✅ Available</td>
    </tr>
    <tr>
      <td><strong>Predictions Analysis</strong></td>
      <td>Analyze the accuracy of match outcome predictions.</td>
      <td align="center">✅ Available</td>
    </tr>
    <tr>
      <td><strong>First-Half Analysis</strong></td>
      <td>Explore first-half results, goals, and team performance.</td>
      <td align="center">✅ Available</td>
    </tr>
    <tr>
      <td><strong>Data Visualization</strong></td>
      <td>Present analytical results through charts and visual summaries.</td>
      <td align="center">🚧 Planned</td>
    </tr>
  </tbody>
</table>

  -----------------------------------------------------------------------

## 📊 Implemented Analyses

The following analyses are currently implemented and accessible through
the terminal menu.

<h3>1. League Overview</h3>

<table>
  <thead>
    <tr>
      <th align="left">Analysis</th>
      <th align="left">Description</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>Number Result Matches</td>
      <td>Counts matches according to the selected result type.</td>
    </tr>
    <tr>
      <td>League Goals Comparison (All Leagues)</td>
      <td>Compares goal statistics across leagues.</td>
    </tr>
    <tr>
      <td>League Goals Comparison (One League)</td>
      <td>Examines goal statistics for a selected league across seasons.</td>
    </tr>
  </tbody>
</table>

<h3>2. League Standings</h3>

<table>
  <thead>
    <tr>
      <th align="left">Analysis</th>
      <th align="left">Description</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>Team Rankings</td>
      <td>Creates a league table by calculating teams' wins, draws, losses, goal difference, and points.</td>
    </tr>
  </tbody>
</table>

<h3>3. Team Performance</h3>

<table>
  <thead>
    <tr>
      <th align="left">Analysis</th>
      <th align="left">Description</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>Wins, Draws and Losses</td>
      <td>Compares the number of wins, draws, and losses for teams.</td>
    </tr>
    <tr>
      <td>Teams Performance Overview</td>
      <td>Summarizes team performance using average points, goals scored, and goals conceded.</td>
    </tr>
    <tr>
      <td>Teams Performance Comparison</td>
      <td>Compares the overall performance of selected teams.</td>
    </tr>
  </tbody>
</table>

<h3>4. Home &amp; Away Performance</h3>

<table>
  <thead>
    <tr>
      <th align="left">Analysis</th>
      <th align="left">Description</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>Home vs Away Results</td>
      <td>Compares a team's results in home and away matches.</td>
    </tr>
    <tr>
      <td>Home Performance Rankings</td>
      <td>Ranks teams based on their home-match performance.</td>
    </tr>
    <tr>
      <td>Away Performance Rankings</td>
      <td>Ranks teams based on their away-match performance.</td>
    </tr>
  </tbody>
</table>

<h3>5. Goal Statistics</h3>

<table>
  <thead>
    <tr>
      <th align="left">Analysis</th>
      <th align="left">Description</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>Highest Scoring Matches</td>
      <td>Finds matches with the highest total number of goals.</td>
    </tr>
    <tr>
      <td>League Goal Distribution</td>
      <td>Shows the frequency distribution of total goals scored in league matches.</td>
    </tr>
    <tr>
      <td>Team Goal Distribution</td>
      <td>Shows the distribution of goals scored by a selected team.</td>
    </tr>
  </tbody>
</table>

<h3>6. Season Comparison</h3>

<table>
  <thead>
    <tr>
      <th align="left">Analysis</th>
      <th align="left">Description</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>Team Performance Across Seasons</td>
      <td>Compares a team's performance across multiple seasons.</td>
    </tr>
    <tr>
      <td>Team Ranking Changes Across Seasons</td>
      <td>Tracks how a team's league position changes across seasons.</td>
    </tr>
  </tbody>
</table>

<h3>7. Prediction Comparison</h3>

<table>
  <thead>
    <tr>
      <th align="left">Analysis</th>
      <th align="left">Description</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>Favorite Prediction Accuracy</td>
      <td>Measures how often the outcome with the lowest pre-match odds is correct.</td>
    </tr>
    <tr>
      <td>Draw, Home and Away Prediction Accuracy</td>
      <td>Measures the accuracy of draw, home-win, and away-win predictions.</td>
    </tr>
  </tbody>
</table>

<h3>8. First-Half Analysis</h3>

<table>
  <thead>
    <tr>
      <th align="left">Analysis</th>
      <th align="left">Description</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>First Half Results</td>
      <td>Counts home wins, draws, and away wins in the first half.</td>
    </tr>
    <tr>
      <td>First Half Goal Distribution</td>
      <td>Analyzes the frequency distribution of first-half goals per match.</td>
    </tr>
    <tr>
      <td>First Half Team Performance</td>
      <td>Evaluates team performance based on first-half results.</td>
    </tr>
    <tr>
      <td>First Half Goal Comparison (All Seasons)</td>
      <td>Compares average first-half goals across leagues over all seasons.</td>
    </tr>
    <tr>
      <td>First Half Goal Comparison (Specific Season)</td>
      <td>Compares average first-half goals across leagues in a selected season.</td>
    </tr>
  </tbody>
</table>

### 🖥️ Terminal Output

The project displays its analysis results directly in the terminal.

<p align="center">
    <em>sub menu sample</em>
    <img src="docs/img/sub-analysis-seasons.png" alt="sub analysis menu for seasons anlysis" width="100%">
  <br>
    <em>One analysis reesult sample</em>
    <img src="docs/img/league-goals-compare-seasons.png" alt="result of leagues data from all seasons" width="100%">
</p>

---

## 📈 Data Visualization

> **Status: Not implemented yet.**

Charts and visual representations are planned for a future release. The
goal is to make the analytical results easier to explore and compare
visually. Screenshots and examples will be added to this section after
the visualization features are implemented.

## 🚀 Getting Started

Follow these steps to run the project locally.

### 1. Clone the repository

``` bash
git clone https://github.com/Amirho3ein-Rezaie/football-analysis-py.git
cd football-analysis-py
```

### 2. Create and activate a virtual environment

**Windows**

``` bash
python -m venv .venv
.venv\Scripts\activate
```

**Linux / macOS**

``` bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

``` bash
python -m pip install -r requirements.txt
```

The project currently uses:

-   NumPy `1.26.4`
-   Pandas `2.2.3`
-   Matplotlib `3.9.4`

### 4. Add the dataset

Place your dataset file inside:

> It is recommended to use the default dataset.

``` text
data/
└── raw/
    └── leagues.csv
```

The data loader supports **CSV**, **JSON**, and **Excel (`.xlsx`)**
files.

The current project configuration uses `leagues.csv` as the test
dataset. To use a different filename, open `main/variables.py`, set
`DEBUG = False`, and enter the dataset filename when the program prompts
you.

### 5. Run the project

From the repository's root directory, run:

``` bash
python manage.py
```

The program loads the dataset and, when needed, prepares it by
standardizing column names and saving the prepared file. Then use the
numbered terminal menus to select an analysis and its corresponding
sub-analysis.

## 🗂️ Project Structure

``` text
football-analysis-py/
│
├── analysis/       # Analysis functions
├── data/
│   ├── raw/        # Original datasets
│   └── prepared/   # Prepared datasets
├── main/           # Main menu and project configuration
├── tools/          # Helper and terminal utility functions
│
├── manage.py       # Application entry point
└── requirements.txt
```

------------------------------------------------------------------------

**Football Analysis with Python**

*Exploring football data, one analysis at a time.* ⚽
