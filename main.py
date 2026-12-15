
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

os.makedirs("outputs", exist_ok=True)

df = pd.read_csv("data/Student.csv")

df = df.drop(columns=['Unnamed: 0'])

print("FIRST FIVE ROWS")
print(df.head())

print("\nDATASET SHAPE")
print(df.shape)

print("\nCOLUMN NAMES")
print(df.columns.tolist())

print("\nDATASET INFORMATION")
df.info()

print("\nMISSING VALUES")
print(df.isnull().sum())

print("\nDUPLICATE ROWS")
print(df.duplicated().sum())

print("\nSTATISTICAL SUMMARY")
print(df.describe())


df = df.drop_duplicates()
df = df.dropna()

df['total_score'] = (
    df['math percentage'] +
    df['reading score percentage'] +
    df['writing score percentage']
)

df['average_score'] = df['total_score'] / 3

df['pass_status'] = (
    (df['math percentage'] >= 0.40) &
    (df['reading score percentage'] >= 0.40) &
    (df['writing score percentage'] >= 0.40)
)

df['pass_status'] = df['pass_status'].map({
    True: 'Pass',
    False: 'Fail'
})

print("\nUPDATED DATASET AFTER CLEANING")
print(df.head())

print("\nPASS STATUS COUNTS")
print(df['pass_status'].value_counts())

print("\nAVERAGE SCORE")
print(df['average_score'].mean())


subjects = [
    'math percentage',
    'reading score percentage',
    'writing score percentage'
]

print("\nOVERALL SCORE SUMMARY")

for subject in subjects:
    print("\n" + subject.upper())
    print("Mean:", df[subject].mean())
    print("Median:", df[subject].median())
    print("Standard Deviation:", df[subject].std())
    print("Minimum:", df[subject].min())
    print("Maximum:", df[subject].max())


groups = [
    "sex",
    "lunch",
    "test preparation course"
]

subjects = [
    "math percentage",
    "reading score percentage",
    "writing score percentage"
]

for group in groups:
    print("\nAVERAGE SCORES BY", group.upper())

    result = df.groupby(group)[subjects].mean()
    print(result)


for subject in subjects:
    plt.figure(figsize=(8, 5))

    sns.histplot(df[subject], kde=True, bins=10)

    plt.title(f'Distribution of {subject}')
    plt.xlabel('Marks')
    plt.ylabel('Number of Students')

    plt.tight_layout()
    plt.savefig(f'outputs/{subject.replace(" ", "_")}_distribution.png')
    plt.close()


for group in groups:
    for subject in subjects:
        plt.figure(figsize=(10, 6))

        sns.boxplot(x=group, y=subject, data=df)

        plt.title(f'{subject} by {group}')
        plt.xlabel(group)
        plt.ylabel("Marks")

        plt.tight_layout()

        filename = group.replace(" ", "_") + "_" + subject.replace(" ", "_")
        plt.savefig(f'outputs/{filename}_boxplot.png')

        plt.close()


score_columns = [
    'math percentage',
    'reading score percentage',
    'writing score percentage'
]

correlation = df[score_columns].corr()

print("\nCORRELATION MATRIX")
print(correlation)

plt.figure(figsize=(8, 6))

sns.heatmap(
    correlation,
    annot=True,
    cmap="coolwarm",
    vmin=-1,
    vmax=1
)

plt.title("Correlation Between Subject Scores")
plt.tight_layout()
plt.savefig("outputs/correlation_heatmap.png")
plt.show()
plt.close()


top_10=df.sort_values(by='average_score', ascending=False).head(10)

print("\nTOP 10 STUDENTS BASED ON AVERAGE SCORE")
print(top_10[['sex', 'math percentage', 'reading score percentage',
              'writing score percentage', 'average_score']])

total_students=len(df)
passed_students=(df['pass_status']=='Pass').sum()
pass_percentage=(passed_students/total_students)*100

print('\nPASSING STATISTICS')
print('total students: ', total_students)
print('passed students: ', passed_students)
print('pass percentage: ', pass_percentage,"%")     
print('students failed: ', total_students-passed_students)
print('fail percentage: ', 100-pass_percentage)


factors=["sex", "lunch", "test preparation course", "parental level of education", "race/ethnicity"]

subjects=["math percentage",
    "reading score percentage",
    "writing score percentage"]

factors = [
    "sex",
    "lunch",
    "test preparation course",
    "parental level of education",
    "race/ethnicity"
]

subjects = [
    "math percentage",
    "reading score percentage",
    "writing score percentage"
]

for factor in factors:
    print("\nAVERAGE SCORES BY", factor.upper())
    result = df.groupby(factor)[subjects].mean()
    print(result)

for factor in factors:
    print("\n", factor.upper())

    result = df.groupby(factor)['average_score'].mean() * 100

    print(result.sort_values(ascending=False).round(2))


factors = [
    "sex",
    "lunch",
    "parental level of education",
    "test preparation course",
    "race/ethnicity"
]

print("\nGROUP-WISE PERFORMANCE AND PASS RATE")

for factor in factors:

    print("\n", factor.upper())

    result = df.groupby(factor).agg(
        average_score=("average_score", "mean"),
        total_students=("pass_status", "count"),
        passed_students=("pass_status", lambda x: (x == "Pass").sum())
    )

    result["average_score"] = result["average_score"] * 100

    result["pass_percentage"] = (
        result["passed_students"] / result["total_students"] * 100
    )

    print(result.round(2))

print("\nSUBJECT-WISE STUDENTS NEEDING SUPPORT")

subjects = [
    "math percentage",
    "reading score percentage",
    "writing score percentage"
]

for subject in subjects:

    below_pass = df[df[subject] < 0.40]

    print("\n", subject.upper())
    print("Students below 40%:", len(below_pass))
    print("Percentage:", round(len(below_pass) / len(df) * 100, 2), "%")


for factor in factors:

    pass_rates = df.groupby(factor)["pass_status"].apply(
        lambda x: (x == "Pass").mean() * 100
    )

    plt.figure(figsize=(9, 5))

    sns.barplot(x=pass_rates.index, y=pass_rates.values)

    plt.title("Pass Percentage by " + factor)
    plt.xlabel(factor)
    plt.ylabel("Pass Percentage (%)")
    plt.xticks(rotation=30)

    plt.tight_layout()

    filename = factor.replace("/", "_").replace(" ", "_")

    filepath = os.path.join("outputs", filename + "_pass_rate.png")

    plt.savefig(filepath)

    plt.close()

    print("Saved:", filepath)
