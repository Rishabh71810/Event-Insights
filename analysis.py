"""
Event Insights - Data-Driven Event Planning and Analysis System
================================================================
Analyzes historical event data to identify trends, patterns, and insights
for effective event planning and decision-making.
"""

import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np
import os

# ── Configuration ──────────────────────────────────────────────
DATA_PATH = os.path.join(os.path.dirname(__file__), 'data', 'events.csv')
OUTPUT_DIR = os.path.join(os.path.dirname(__file__), 'static')
os.makedirs(OUTPUT_DIR, exist_ok=True)

sns.set_theme(style="whitegrid", palette="muted")
plt.rcParams['figure.figsize'] = (10, 6)
plt.rcParams['figure.dpi'] = 100


def load_data():
    """Load and preprocess the event dataset."""
    df = pd.read_csv(DATA_PATH)
    df['Date'] = pd.to_datetime(df['Date'])
    df['Month'] = df['Date'].dt.month_name()
    df['Year'] = df['Date'].dt.year
    df['Attendance_Rate'] = (df['Actual_Attendance'] / df['Expected_Attendance'] * 100).round(2)
    df['Budget_Utilization'] = (df['Actual_Expense'] / df['Budget'] * 100).round(2)
    df['Cost_Per_Attendee'] = (df['Actual_Expense'] / df['Actual_Attendance']).round(2)
    df['Registration_Conversion'] = (df['Actual_Attendance'] / df['Registrations'] * 100).round(2)
    return df


def print_summary(df):
    """Print key summary statistics."""
    print("=" * 60)
    print("       EVENT INSIGHTS - SUMMARY REPORT")
    print("=" * 60)
    print(f"\nTotal Events Analyzed    : {len(df)}")
    print(f"Date Range               : {df['Date'].min().date()} to {df['Date'].max().date()}")
    print(f"Total Attendance         : {df['Actual_Attendance'].sum():,}")
    print(f"Total Expenses           : Rs. {df['Actual_Expense'].sum():,.0f}")
    print(f"Average Feedback Rating  : {df['Feedback_Rating'].mean():.2f} / 5.0")
    print(f"Average Attendance Rate  : {df['Attendance_Rate'].mean():.1f}%")
    print(f"Average Budget Utilization: {df['Budget_Utilization'].mean():.1f}%")

    print("\n── Event Type Distribution ──")
    type_stats = df.groupby('Event_Type').agg(
        Count=('Event_ID', 'count'),
        Avg_Attendance=('Actual_Attendance', 'mean'),
        Avg_Rating=('Feedback_Rating', 'mean'),
        Avg_Expense=('Actual_Expense', 'mean')
    ).round(1)
    print(type_stats.to_string())

    print("\n── Top 5 Events by Attendance ──")
    top = df.nlargest(5, 'Actual_Attendance')[['Event_Name', 'Event_Type', 'Actual_Attendance', 'Feedback_Rating']]
    print(top.to_string(index=False))

    print("\n── Top 5 Most Cost-Efficient Events ──")
    efficient = df.nsmallest(5, 'Cost_Per_Attendee')[['Event_Name', 'Event_Type', 'Cost_Per_Attendee', 'Feedback_Rating']]
    print(efficient.to_string(index=False))


# ── Visualization Functions ────────────────────────────────────

def plot_attendance_by_type(df):
    """Bar chart: Average attendance by event type."""
    fig, ax = plt.subplots()
    data = df.groupby('Event_Type')['Actual_Attendance'].mean().sort_values(ascending=False)
    colors = sns.color_palette("viridis", len(data))
    data.plot(kind='bar', ax=ax, color=colors, edgecolor='black')
    ax.set_title('Average Attendance by Event Type', fontsize=14, fontweight='bold')
    ax.set_xlabel('Event Type')
    ax.set_ylabel('Average Attendance')
    ax.tick_params(axis='x', rotation=0)
    for i, v in enumerate(data):
        ax.text(i, v + 10, f'{v:.0f}', ha='center', fontweight='bold')
    plt.tight_layout()
    fig.savefig(os.path.join(OUTPUT_DIR, 'attendance_by_type.png'))
    plt.close(fig)
    print("  [Saved] attendance_by_type.png")


def plot_budget_vs_expense(df):
    """Grouped bar chart: Budget vs Actual Expense per event type."""
    fig, ax = plt.subplots()
    data = df.groupby('Event_Type')[['Budget', 'Actual_Expense']].mean()
    data.plot(kind='bar', ax=ax, color=['#3498db', '#e74c3c'], edgecolor='black')
    ax.set_title('Average Budget vs Actual Expense by Event Type', fontsize=14, fontweight='bold')
    ax.set_xlabel('Event Type')
    ax.set_ylabel('Amount (Rs.)')
    ax.tick_params(axis='x', rotation=0)
    ax.legend(['Budget', 'Actual Expense'])
    plt.tight_layout()
    fig.savefig(os.path.join(OUTPUT_DIR, 'budget_vs_expense.png'))
    plt.close(fig)
    print("  [Saved] budget_vs_expense.png")


def plot_feedback_distribution(df):
    """Histogram: Feedback rating distribution."""
    fig, ax = plt.subplots()
    ax.hist(df['Feedback_Rating'], bins=10, color='#2ecc71', edgecolor='black', alpha=0.8)
    ax.axvline(df['Feedback_Rating'].mean(), color='red', linestyle='--', label=f"Mean: {df['Feedback_Rating'].mean():.2f}")
    ax.set_title('Feedback Rating Distribution', fontsize=14, fontweight='bold')
    ax.set_xlabel('Rating')
    ax.set_ylabel('Number of Events')
    ax.legend()
    plt.tight_layout()
    fig.savefig(os.path.join(OUTPUT_DIR, 'feedback_distribution.png'))
    plt.close(fig)
    print("  [Saved] feedback_distribution.png")


def plot_attendance_trend(df):
    """Line chart: Attendance trend over time."""
    fig, ax = plt.subplots()
    monthly = df.sort_values('Date').set_index('Date')['Actual_Attendance']
    ax.plot(monthly.index, monthly.values, marker='o', color='#9b59b6', linewidth=2, markersize=5)
    ax.fill_between(monthly.index, monthly.values, alpha=0.15, color='#9b59b6')
    ax.set_title('Attendance Trend Over Time', fontsize=14, fontweight='bold')
    ax.set_xlabel('Date')
    ax.set_ylabel('Attendance')
    plt.xticks(rotation=45)
    plt.tight_layout()
    fig.savefig(os.path.join(OUTPUT_DIR, 'attendance_trend.png'))
    plt.close(fig)
    print("  [Saved] attendance_trend.png")


def plot_cost_per_attendee(df):
    """Horizontal bar: Cost per attendee by event."""
    fig, ax = plt.subplots(figsize=(10, 8))
    data = df.sort_values('Cost_Per_Attendee', ascending=True)
    colors = ['#e74c3c' if x > data['Cost_Per_Attendee'].mean() else '#2ecc71' for x in data['Cost_Per_Attendee']]
    ax.barh(data['Event_Name'], data['Cost_Per_Attendee'], color=colors, edgecolor='black')
    ax.axvline(data['Cost_Per_Attendee'].mean(), color='blue', linestyle='--', label=f"Avg: Rs.{data['Cost_Per_Attendee'].mean():.0f}")
    ax.set_title('Cost Per Attendee by Event', fontsize=14, fontweight='bold')
    ax.set_xlabel('Cost Per Attendee (Rs.)')
    ax.legend()
    plt.tight_layout()
    fig.savefig(os.path.join(OUTPUT_DIR, 'cost_per_attendee.png'))
    plt.close(fig)
    print("  [Saved] cost_per_attendee.png")


def plot_registration_vs_attendance(df):
    """Scatter plot: Registrations vs Actual Attendance."""
    fig, ax = plt.subplots()
    types = df['Event_Type'].unique()
    colors = sns.color_palette("bright", len(types))
    for i, etype in enumerate(types):
        subset = df[df['Event_Type'] == etype]
        ax.scatter(subset['Registrations'], subset['Actual_Attendance'], label=etype,
                   color=colors[i], s=80, edgecolor='black', alpha=0.8)
    # Perfect conversion line
    max_val = max(df['Registrations'].max(), df['Actual_Attendance'].max())
    ax.plot([0, max_val], [0, max_val], 'k--', alpha=0.3, label='100% Conversion')
    ax.set_title('Registrations vs Actual Attendance', fontsize=14, fontweight='bold')
    ax.set_xlabel('Registrations')
    ax.set_ylabel('Actual Attendance')
    ax.legend()
    plt.tight_layout()
    fig.savefig(os.path.join(OUTPUT_DIR, 'registration_vs_attendance.png'))
    plt.close(fig)
    print("  [Saved] registration_vs_attendance.png")


def plot_event_type_pie(df):
    """Pie chart: Event type distribution."""
    fig, ax = plt.subplots()
    counts = df['Event_Type'].value_counts()
    colors = sns.color_palette("pastel", len(counts))
    wedges, texts, autotexts = ax.pie(counts.values, labels=counts.index, autopct='%1.1f%%',
                                       colors=colors, startangle=90, textprops={'fontsize': 11})
    for w in wedges:
        w.set_edgecolor('black')
    ax.set_title('Event Type Distribution', fontsize=14, fontweight='bold')
    plt.tight_layout()
    fig.savefig(os.path.join(OUTPUT_DIR, 'event_type_pie.png'))
    plt.close(fig)
    print("  [Saved] event_type_pie.png")


def plot_correlation_heatmap(df):
    """Heatmap: Correlation between numeric variables."""
    fig, ax = plt.subplots(figsize=(10, 8))
    numeric_cols = ['Expected_Attendance', 'Actual_Attendance', 'Registrations',
                    'Budget', 'Actual_Expense', 'Feedback_Rating', 'Duration_Hours',
                    'Sponsor_Count', 'Attendance_Rate', 'Budget_Utilization', 'Cost_Per_Attendee']
    corr = df[numeric_cols].corr()
    sns.heatmap(corr, annot=True, fmt='.2f', cmap='coolwarm', center=0, ax=ax,
                square=True, linewidths=0.5)
    ax.set_title('Correlation Heatmap', fontsize=14, fontweight='bold')
    plt.tight_layout()
    fig.savefig(os.path.join(OUTPUT_DIR, 'correlation_heatmap.png'))
    plt.close(fig)
    print("  [Saved] correlation_heatmap.png")


def generate_all_charts(df):
    """Generate all visualization charts."""
    print("\nGenerating Charts...")
    print("-" * 40)
    plot_attendance_by_type(df)
    plot_budget_vs_expense(df)
    plot_feedback_distribution(df)
    plot_attendance_trend(df)
    plot_cost_per_attendee(df)
    plot_registration_vs_attendance(df)
    plot_event_type_pie(df)
    plot_correlation_heatmap(df)
    print("-" * 40)
    print(f"All charts saved to: {OUTPUT_DIR}/\n")


# ── Main ───────────────────────────────────────────────────────

if __name__ == '__main__':
    df = load_data()
    print_summary(df)
    generate_all_charts(df)
    print("Analysis complete!")
