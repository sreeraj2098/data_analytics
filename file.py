import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("movies.csv")

# Show first rows
print(df.head())

# -----------------------------
# INSIGHT 1
# Budget vs Gross Correlation
# -----------------------------
print("\nInsight 1: Budget vs Gross")
print(df[['budget', 'gross']].corr())

# -----------------------------
# INSIGHT 2
# Votes vs Score Correlation
# -----------------------------
print("\nInsight 2: Votes vs Score")
print(df[['votes', 'score']].corr())

# -----------------------------
# INSIGHT 3
# Top Directors by Gross
# -----------------------------
print("\nInsight 3: Top Directors")
print(
    df.groupby('director')['gross']
    .mean()
    .sort_values(ascending=False)
    .head(5)
)

# -----------------------------
# INSIGHT 4
# Runtime vs Score
# -----------------------------
print("\nInsight 4: Runtime vs Score")
print(df[['runtime', 'score']].corr())

# -----------------------------
# INSIGHT 5
# ROI Analysis
# -----------------------------
df['roi'] = df['gross'] / df['budget']

print("\nInsight 5: Top ROI Movies")
print(
    df[['name', 'budget', 'gross', 'roi']]
    .sort_values(by='roi', ascending=False)
    .head(5)
)

# -----------------------------
# Visualization
# -----------------------------
sns.scatterplot(x='budget', y='gross', data=df)
plt.title("Budget vs Gross")
plt.show()