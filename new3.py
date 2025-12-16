import pandas as pd
import matplotlib.pyplot as plt

# -----------------------------
# 1. Create Sample DataFrame
# -----------------------------
data = {
    'day': ['Mon', 'Tue', 'Wed', 'Thu', 'Fri'],
    'visitors': [120, 340, 230, 450, 560],
    'sales': [50, 120, 90, 180, 220],
    'rating': [3.5, 4.0, 3.8, 4.2, 4.5]
}

df = pd.DataFrame(data)
print(df)

# -----------------------------
# 2. Line Plot
# -----------------------------
plt.figure(figsize=(8, 4))
df.plot(x='day', y='visitors', marker='o')
plt.title("Visitors Per Day")
plt.xlabel("Day")
plt.ylabel("Visitors")
plt.grid(True)
plt.show()

# -----------------------------
# 3. Bar Chart
# -----------------------------
plt.figure(figsize=(8, 4))
df.plot(kind='bar', x='day', y='sales', legend=False)
plt.title("Sales Per Day")
plt.xlabel("Day")
plt.ylabel("Sales")
plt.show()

# -----------------------------
# 4. Scatter Plot
# -----------------------------
plt.figure(figsize=(8, 4))
df.plot(kind='scatter', x='visitors', y='sales')
plt.title("Visitors vs Sales")
plt.xlabel("Visitors")
plt.ylabel("Sales")
plt.grid(True)
plt.show()

# -----------------------------
# 5. Histogram
# -----------------------------
plt.figure(figsize=(8, 4))
df['rating'].plot(kind='hist', bins=5)
plt.title("Distribution of Ratings")
plt.xlabel("Rating")
plt.show()

# -----------------------------
# 6. Box Plot
# -----------------------------
plt.figure(figsize=(6, 4))
df[['visitors','sales']].plot(kind='box')
plt.title("Visitors & Sales Spread")
plt.show()

# -----------------------------
# 7. Pie Chart
# -----------------------------
plt.figure(figsize=(6, 6))
df['day'].value_counts().plot(kind='pie', autopct='%1.1f%%')
plt.title("Days Distribution")
plt.ylabel("")    # removes default label
plt.show()