import pandas as pd

# Read the career dataset
df = pd.read_csv("data/careers.csv")

# Display the complete dataset
print(df)

# Display the first 5 records
print("\nFirst 5 careers:")
print(df.head())

# Display the number of rows and columns
print("\nDataset shape:")
print(df.shape)

# Display column information
print("\nDataset information:")
print(df.info())




# 1. Check missing values
print("\nMissing values:")
print(df.isnull().sum())

# 2. Check duplicate rows
print("\nDuplicate rows:")
print(df.duplicated().sum())

# 3. Check unique stream names
print("\nAvailable streams:")
print(df["stream"].unique())

# 4. Check unique career names
print("\nAvailable careers:")
print(df["career"].unique())

# 5. Check dataset size
print("\nTotal records:", len(df))




# Exploratory Data Analysis

# Count careers in each stream
print("\nCareers by stream:")
print(df["stream"].value_counts())

# Count each career
print("\nCareer names:")
print(df["career"].value_counts())

# Count how often each subject appears
print("\nSubject information:")
print(df["subjects"].value_counts())





# Analyze career interests

interest_counts = (
    df["interests"]
    .str.split(";")
    .explode()
    .str.strip()
    .value_counts()
)

print("\nMost common career interests:")
print(interest_counts)


# Analyze career skills

skill_counts = (
    df["skills"]
    .str.split(";")
    .explode()
    .str.strip()
    .value_counts()
)

print("\nMost common career skills:")
print(skill_counts)



import matplotlib.pyplot as plt
import seaborn as sns

# Convert interest counts into a DataFrame
interest_chart_data = interest_counts.reset_index()

# Rename columns
interest_chart_data.columns = ["Interest", "Count"]

# Create chart
plt.figure(figsize=(10, 5))

sns.barplot(
    data=interest_chart_data,
    x="Count",
    y="Interest"
)

plt.title("Career Interests in Our Sample Dataset")
plt.xlabel("Number of Career Records")
plt.ylabel("Interests")

plt.tight_layout()

# Save chart
plt.savefig("data/career_interests.png")

# Display chart
plt.show()



# Prepare skills chart data
skill_chart_data = skill_counts.reset_index()
skill_chart_data.columns = ["Skill", "Count"]

plt.figure(figsize=(10, 5))

sns.barplot(
    data=skill_chart_data,
    x="Count",
    y="Skill"
)

plt.title("Skills Across Sample Careers")
plt.xlabel("Number of Career Records")
plt.ylabel("Skills")

plt.tight_layout()
plt.savefig("data/career_skills.png")
plt.show()
