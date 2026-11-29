import pandas as pd
import matplotlib.pyplot as plt

def analyze_habits(filepath):
    df = pd.read_csv(filepath)
    
    # Calculate a daily consistency score (out of 100)
    df["Study_Score"] = (df["Study_Hours"] / 6.0).clip(upper=1.0) * 40
    df["Fitness_Score"] = (df["Workout_Minutes"] / 60.0).clip(upper=1.0) * 30
    df["Sleep_Score"] = (df["Sleep_Hours"] / 7.5).clip(upper=1.0) * 30
    df["Consistency_Score"] = (df["Study_Score"] + df["Fitness_Score"] + df["Sleep_Score"]).round(1)
    
    print("=== 14-Day Student Productivity & Fitness Report ===")
    print(f"Average Study Hours/Day   : {df['Study_Hours'].mean():.2f} hrs")
    print(f"Average Calorie Intake    : {df['Calories_Intake'].mean():.0f} kcal")
    print(f"Average Consistency Score : {df['Consistency_Score'].mean():.1f} / 100")
    
    corr = df["Sleep_Hours"].corr(df["Study_Hours"])
    print(f"Correlation (Sleep vs Study Hours): {corr:.2f}")
    
    df.to_csv("habit_scored_report.csv", index=False)
    
    plt.figure(figsize=(10, 5))
    plt.plot(df["Date"], df["Consistency_Score"], marker="o", color="#8E44AD", linewidth=2, label="Daily Consistency Score")
    plt.axhline(df["Consistency_Score"].mean(), color="#E67E22", linestyle="--", label=f"Mean Score ({df['Consistency_Score'].mean():.1f})")
    plt.xticks(rotation=45, ha="right")
    plt.ylim(0, 105)
    plt.ylabel("Consistency Score (0–100)")
    plt.title("14-Day Study & Fitness Consistency Trend")
    plt.legend()
    plt.tight_layout()
    plt.savefig("consistency_trend.png", dpi=300)
    print("\nChart saved as 'consistency_trend.png'")

if __name__ == "__main__":
    analyze_habits("daily_habit_logs.csv")
