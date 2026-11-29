# Student Study & Fitness Habit Analytics

A personal data tracking and analytics script that evaluates daily study hours, workout duration, calorie intake, and sleep patterns to compute a daily consistency score and correlation metrics.

## Features
- Computes a weighted Consistency Score (Study 40%, Fitness 30%, Sleep 30%).
- Calculates statistical correlation between sleep hours and study productivity.
- Generates a 14-day trend plot (`consistency_trend.png`).

## How to Run
```bash
pip install -r requirements.txt
python habit_tracker.py
```

## Output Preview
![Consistency Trend](consistency_trend.png)
