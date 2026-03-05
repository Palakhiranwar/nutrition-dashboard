import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Dark mode
plt.style.use("dark_background")
sns.set_theme(style="darkgrid")

# 1. Load dataset
df = pd.read_csv("data/nutrition_data.csv")

# 2. Preview
print("Preview of dataset:")
print(df.head())

# 3. Summary stats
print("\nSummary stats:")
print(df.describe())

# 4. Convert date
df["Date"] = pd.to_datetime(df["Date"], dayfirst=True)

# 5. Daily calories
daily_calories = df.groupby("Date")["Calories"].sum()

# 6. Average by meal
avg_by_meal = df.groupby("Meal_Type")[["Calories", "Protein_g", "Iron-mg"]].mean()
print("\nAverage by meal type:")
print(avg_by_meal)

# 7. Top 10 high-calorie foods
top_foods = df.groupby("Food_Item")["Calories"].mean().sort_values(ascending=False).head(10)

# ---------------------------
#       DASHBOARD
# ---------------------------

fig = plt.figure(figsize=(18, 10))
fig.suptitle("✨ Nutrition Dashboard ✨", fontsize=22, fontweight="bold")

# --- Plot 1: Daily Calories ---
ax1 = plt.subplot(2, 2, 1)
sns.lineplot(x=daily_calories.index, y=daily_calories.values, marker="o", color="#00bfff", ax=ax1)
ax1.set_title("Daily Total Calories", fontsize=14)
ax1.set_xlabel("Date")
ax1.set_ylabel("Calories")
plt.setp(ax1.get_xticklabels(), rotation=45)

# --- Plot 2: Calories per Meal Type ---
ax2 = plt.subplot(2, 2, 2)
sns.barplot(x=avg_by_meal.index, y=avg_by_meal["Calories"], palette="viridis", ax=ax2)
ax2.set_title("Average Calories per Meal Type", fontsize=14)
plt.setp(ax2.get_xticklabels(), rotation=20)

# --- Plot 3: Top High-Calorie Foods ---
ax3 = plt.subplot(2, 2, 3)
sns.barplot(x=top_foods.index, y=top_foods.values, palette="Reds", ax=ax3)
ax3.set_title("Top 10 High-Calorie Foods", fontsize=14)
ax3.set_ylabel("Avg Calories")
plt.setp(ax3.get_xticklabels(), rotation=45)

# --- Plot 4: Protein vs Calories ---
ax4 = plt.subplot(2, 2, 4)
sns.scatterplot(data=df, x="Calories", y="Protein_g", color="#7CFC00", s=60, ax=ax4)
ax4.set_title("Protein vs Calories", fontsize=14)

plt.tight_layout(rect=[0, 0, 1, 0.95])
plt.show()