# 🏆 FIFA World Cup 2026 Simulator

A Python-based simulator for the **FIFA World Cup 2026**, featuring realistic group-stage matches, knockout rounds, statistical tournament simulations, and an interactive web interface built with Streamlit.

---

## 📌 Project Overview

This project simulates the complete FIFA World Cup tournament using team statistics such as:

- Attack Rating
- Defense Rating
- FIFA Ranking

Each match is simulated using the **Poisson Distribution**, providing realistic football scores and tournament outcomes.

The application also provides an interactive graphical interface for managing the tournament.

---

## ✨ Features

- ⚽ Load teams from CSV file
- 🎲 Automatic group draw (8 groups)
- 📊 Group stage simulation
- 🏆 Knockout stage simulation
- ⏱ Extra Time simulation
- 🎯 Penalty Shootout simulation
- 📈 Championship probability simulation (Monte Carlo)
- 🌳 Interactive knockout bracket
- 📋 Automatic group tables
- 📊 Statistical visualization using Matplotlib
- 💻 Interactive interface with Streamlit

---

## 🛠 Technologies Used

| Technology | Purpose |
|------------|---------|
| Python | Core programming language |
| Streamlit | Interactive web application |
| NumPy | Poisson distribution and numerical calculations |
| Pandas | CSV data processing |
| Matplotlib | Statistical charts |
| Git | Version control |
| GitHub | Source code hosting |
| PyCharm | Development environment |

---

## 📂 Project Structure

```text
WorldCupSimulator/
│
├── app.py
├── main.py
├── simulator_worldcup.py
├── requirements.txt
├── teams_worldcup_2026.csv
│
├── models/
│   ├── team.py
│   ├── match.py
│   ├── group.py
│   └── knockout.py
│
├── ui/
│   ├── bracket.py
│   ├── group_table.py
│   └── simulations.py
│
└── README.md
```

---

## 🚀 Running the Application

After installing the required dependencies, start the application using one of the following methods.

### Method 1 (Recommended)

```bash
python main.py
```

This command automatically launches the Streamlit application in your default web browser.

### Method 2

```bash
streamlit run app.py
```

After the server starts, open your browser and navigate to:

```text
http://localhost:8501
```

### Application Workflow

1. Load the teams dataset.
2. Draw the World Cup groups.
3. Simulate the group stage.
4. View the group standings.
5. Simulate the knockout stage.
6. View the champion.
7. Run multiple tournament simulations.
8. Analyze championship probabilities.

## ⚙️ Installation

Clone the repository

```bash
git clone https://github.com/JOJOLEGEND86/WorldCupSimulator.git
```

Move into the project directory

```bash
cd WorldCupSimulator
```

Install dependencies

```bash
pip install -r requirements.txt
```

Run the application

```bash
python main.py
```

or

```bash
streamlit run app.py
```

---

## 🎮 Application Workflow

1. Load Teams
2. Draw Groups
3. Play Group Stage
4. Display Group Tables
5. Play Knockout Stage
6. Show Champion
7. Run Tournament Simulations
8. Display Championship Probability Chart

---

## ⚽ Match Simulation Algorithm

Each match uses the Poisson Distribution to estimate the number of goals scored.

The simulation also supports:

- Extra Time
- Penalty Shootouts
- Team attack and defense ratings
- FIFA ranking influence

---

## 📊 Statistical Simulation

The application can simulate the tournament thousands of times (Monte Carlo Simulation) to estimate each team's probability of becoming champion.

---

## 👨‍💻 Developer

**Arman Pour Hossein**

Computer Engineering Student

Hamedan University of Technology

40413503

---


![Python](https://img.shields.io/badge/Python-3.14-blue)

![Streamlit](https://img.shields.io/badge/Streamlit-App-red)

![GitHub](https://img.shields.io/badge/GitHub-Repository-black)

![License](https://img.shields.io/badge/License-Academic-green)

## 📜 License

This project was developed as the final project for the **Advanced Programming** course.
