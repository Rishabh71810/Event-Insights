# Event Insights - Data-Driven Event Planning and Analysis System

A data analytics system that analyzes historical event data to identify trends, patterns, and insights for effective event planning and decision-making. Built as a BCA Semester VI project.

## Table of Contents

- [Introduction](#introduction)
- [Problem Statement](#problem-statement)
- [Objectives](#objectives)
- [Features](#features)
- [Tech Stack](#tech-stack)
- [Project Structure](#project-structure)
- [Installation & Setup](#installation--setup)
- [Usage](#usage)
- [Screenshots](#screenshots)
- [Data Description](#data-description)
- [Analysis & Insights](#analysis--insights)
- [Applications](#applications)
- [Limitations](#limitations)
- [References](#references)

---

## Introduction

Event management involves planning, organizing, and executing events such as academic, corporate, and social programs. Traditional event planning is often based on assumptions and past experience, which may result in inefficient planning. With the availability of event-related data, data analytics can be used to analyze trends and patterns. This project focuses on using data analytics techniques to provide insights that help improve event planning and decision-making.

## Problem Statement

Event organizers often face difficulties due to lack of proper analysis of past event data. Existing systems do not provide insights related to attendance trends, cost management, or participant preferences. This leads to poor planning and inefficient resource utilization. A data-driven analytics system is required to overcome these challenges.

## Objectives

- Analyze historical event data
- Identify trends and patterns in event performance
- Generate analytical insights for effective planning
- Visualize event data using interactive charts and reports

## Features

### Interactive Dashboard
- **6 Summary Cards** with animated counters showing key metrics (Total Events, Attendance, Expenses, Avg Rating, Attendance Rate, Budget Utilization)
- **Sidebar Navigation** with 5 sections: Overview, Analytics, Trends, Comparison, and Event Data
- **Event Type Filter** that dynamically updates all charts and statistics
- **Searchable & Sortable Data Table** for exploring individual events

### 11 Interactive Visualizations (Chart.js)
| Chart | Type | Section | Purpose |
|-------|------|---------|---------|
| Event Type Distribution | Doughnut | Overview | Shows proportion of event categories |
| Attendance by Event Type | Bar | Overview | Compares average attendance across types |
| Budget vs Actual Expense | Bar / Radar (toggle) | Analytics | Identifies budget overruns/savings |
| Cost Per Attendee | Horizontal Bar | Analytics | Highlights cost efficiency per event |
| Feedback Rating Distribution | Histogram | Analytics | Shows quality distribution across events |
| Attendance Trend Over Time | Line (filled) | Trends | Tracks attendance changes chronologically |
| Registrations vs Attendance | Scatter | Trends | Analyzes registration-to-attendance conversion |
| Monthly Event Frequency | Polar Area | Trends | Reveals seasonal event patterns |
| Multi-Metric Radar Comparison | Radar | Comparison | Compares event types across 5 metrics |
| Sponsor Count vs Rating | Bubble | Comparison | Correlates sponsorship with satisfaction |
| Duration vs Attendance | Scatter | Comparison | Explores relationship between event length and turnout |

### API Endpoints
| Endpoint | Description |
|----------|-------------|
| `GET /` | Serves the dashboard |
| `GET /api/summary` | Returns summary statistics as JSON |
| `GET /api/events` | Returns all event data as JSON |
| `GET /api/type-stats` | Returns statistics grouped by event type |

## Tech Stack

| Component | Technology |
|-----------|------------|
| **Back End** | Python 3, Flask |
| **Front End** | HTML5, CSS3, JavaScript |
| **Charts** | Chart.js 4.x |
| **Icons** | Font Awesome 6 |
| **Data Analysis** | Pandas, NumPy |
| **Static Visualizations** | Matplotlib, Seaborn |
| **Database** | CSV |

## Project Structure

```
Event-Insights/
├── data/
│   └── events.csv                # Historical event dataset (30 events)
├── dashboard/
│   └── index.html                # Interactive web dashboard
├── static/
│   ├── style.css                 # Dashboard styles
│   ├── attendance_by_type.png    # Generated chart
│   ├── attendance_trend.png      # Generated chart
│   ├── budget_vs_expense.png     # Generated chart
│   ├── correlation_heatmap.png   # Generated chart
│   ├── cost_per_attendee.png     # Generated chart
│   ├── event_type_pie.png        # Generated chart
│   ├── feedback_distribution.png # Generated chart
│   └── registration_vs_attendance.png # Generated chart
├── analysis.py                   # Core data analysis & visualization engine
├── app.py                        # Flask web server & API
├── requirements.txt              # Python dependencies
└── README.md
```

## Installation & Setup

### Prerequisites
- Python 3.7 or higher
- pip (Python package manager)

### Steps

1. **Clone the repository**
   ```bash
   git clone https://github.com/Rishabh71810/Event-Insights.git
   cd Event-Insights
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the analysis (terminal output + chart generation)**
   ```bash
   python analysis.py
   ```

4. **Launch the web dashboard**
   ```bash
   python app.py
   ```

5. **Open in browser**
   ```
   http://127.0.0.1:5000
   ```

## Usage

### Terminal Analysis
Running `python analysis.py` outputs:
- Summary statistics (total events, attendance, expenses, ratings)
- Event type distribution with averages
- Top 5 events by attendance
- Top 5 most cost-efficient events
- 8 static chart images saved to `static/`

### Web Dashboard
Running `python app.py` launches an interactive dashboard where you can:
- **Filter** events by type using the dropdown in the top bar
- **Navigate** between sections using the sidebar
- **Hover** over any chart for detailed tooltips
- **Toggle** chart types (e.g., Bar vs Radar for budget comparison)
- **Search** events in the data table
- **Sort** the table by clicking column headers

## Data Description

The dataset (`data/events.csv`) contains **30 historical events** with the following fields:

| Field | Description | Example |
|-------|-------------|---------|
| `Event_ID` | Unique identifier | E001 |
| `Event_Name` | Name of the event | Tech Summit 2023 |
| `Event_Type` | Category (Academic, College, Corporate, Social) | Corporate |
| `Date` | Event date | 2023-01-15 |
| `Location` | Venue | Auditorium A |
| `Expected_Attendance` | Planned attendance | 500 |
| `Actual_Attendance` | Actual turnout | 460 |
| `Registrations` | Number of registrations | 520 |
| `Budget` | Allocated budget (Rs.) | 150000 |
| `Actual_Expense` | Actual spending (Rs.) | 142000 |
| `Feedback_Rating` | Average feedback score (1-5) | 4.5 |
| `Duration_Hours` | Event duration in hours | 8 |
| `Sponsor_Count` | Number of sponsors | 5 |

### Derived Metrics (computed in analysis)
- **Attendance Rate** = (Actual Attendance / Expected Attendance) x 100
- **Budget Utilization** = (Actual Expense / Budget) x 100
- **Cost Per Attendee** = Actual Expense / Actual Attendance
- **Registration Conversion** = (Actual Attendance / Registrations) x 100

## Analysis & Insights

### Key Findings from the Dataset
- **30 events** analyzed across 4 categories spanning Jan 2023 - Sep 2024
- **College events** draw the highest average attendance (~860)
- **Academic events** are the most cost-efficient (lowest cost per attendee)
- **Average feedback rating** across all events: **4.36 / 5.0**
- **Average attendance rate**: **97.3%** (events consistently meet expectations)
- **Budget utilization**: **98.2%** (budgets are well-estimated)
- Strong positive correlation between registrations and actual attendance
- Sponsorship count correlates with event scale but not directly with ratings

## Applications

- College event planning and resource allocation
- Corporate event management and ROI analysis
- Budget analysis and cost optimization
- Decision support system for event organizers

## Limitations

- Depends on the quality and completeness of input data
- Limited to historical data analysis (no real-time processing)
- Does not account for external unpredictable factors (weather, emergencies)
- Dataset is sample data for demonstration purposes

## References

1. Han, J., Kamber, M., & Pei, J. - *Data Mining: Concepts and Techniques*
2. Provost, F., & Fawcett, T. - *Data Science for Business*

---

**Course:** BCA - Semester VI
**Student:** Pari Sharma
**Enrollment No:** ADT23MGTB0394
**Specialization:** TYBCA Sem-VI [ADS]
