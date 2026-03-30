"""
Event Insights - Flask Web Dashboard
=====================================
Serves the HTML dashboard and provides JSON API endpoints
for event data analysis.
"""

from flask import Flask, render_template, jsonify
import pandas as pd
import os
from analysis import load_data, generate_all_charts

app = Flask(__name__, template_folder='dashboard', static_folder='static')


@app.route('/')
def index():
    """Serve the main dashboard."""
    return render_template('index.html')


@app.route('/api/summary')
def api_summary():
    """Return summary statistics as JSON."""
    df = load_data()
    summary = {
        'total_events': len(df),
        'total_attendance': int(df['Actual_Attendance'].sum()),
        'total_expense': float(df['Actual_Expense'].sum()),
        'avg_rating': round(float(df['Feedback_Rating'].mean()), 2),
        'avg_attendance_rate': round(float(df['Attendance_Rate'].mean()), 1),
        'avg_budget_utilization': round(float(df['Budget_Utilization'].mean()), 1),
    }
    return jsonify(summary)


@app.route('/api/events')
def api_events():
    """Return all events as JSON."""
    df = load_data()
    return jsonify(df.to_dict(orient='records'))


@app.route('/api/type-stats')
def api_type_stats():
    """Return statistics grouped by event type."""
    df = load_data()
    stats = df.groupby('Event_Type').agg(
        count=('Event_ID', 'count'),
        avg_attendance=('Actual_Attendance', 'mean'),
        avg_rating=('Feedback_Rating', 'mean'),
        avg_expense=('Actual_Expense', 'mean'),
        total_expense=('Actual_Expense', 'sum'),
    ).round(1).reset_index()
    return jsonify(stats.to_dict(orient='records'))


if __name__ == '__main__':
    # Generate charts on startup
    df = load_data()
    generate_all_charts(df)
    print("\nStarting Event Insights Dashboard...")
    print("Open http://127.0.0.1:5000 in your browser\n")
    app.run(debug=True)
