# Student Performance Analysis Using Python

## 1. Project Overview

Student Performance Analysis is a data analysis project that explores students' academic performance in Mathematics, Reading, and Writing.

The project uses Python libraries such as Pandas, Matplotlib, and Seaborn to perform Exploratory Data Analysis (EDA), identify patterns, compare student groups, examine relationships between subject scores, and identify students who may require additional academic support.

The main objective is to understand the factors associated with students' academic performance through statistical analysis and data visualization.

## 2. Project Objectives

- Explore the distribution of Mathematics, Reading, and Writing scores.
- Calculate mean, median, standard deviation, minimum, and maximum scores.
- Compare academic performance based on gender, lunch type, parental education, test preparation, and race/ethnicity.
- Analyze correlations between the three subject scores.
- Calculate the overall pass percentage.
- Identify student groups that may require additional academic support.
- Visualize findings using histograms, boxplots, heatmaps, and bar charts.

## 3. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Programming language |
| Pandas | Data manipulation and analysis |
| Matplotlib | Data visualization |
| Seaborn | Statistical visualization |
| CSV | Dataset format |

## 4. Project Structure

```text
student_performance_analysis/
│
├── data/
│   └── Student.csv
│
├── outputs/
│   ├── math_percentage_distribution.png
│   ├── reading_score_percentage_distribution.png
│   ├── writing_score_percentage_distribution.png
│   ├── correlation_heatmap.png
│   ├── sex_pass_rate.png
│   ├── lunch_pass_rate.png
│   ├── parental_level_of_education_pass_rate.png
│   ├── test_preparation_course_pass_rate.png
│   └── race_ethnicity_pass_rate.png
│
├── main.py
│
└── README.md
```

Additional boxplots and visualizations are also generated inside the outputs folder.

## 5. Dataset Description

The project uses the Student Performance dataset containing information about students' demographic backgrounds and academic scores.

Important features include:

- **sex:** Gender of the student.
- **race/ethnicity:** Student's race/ethnicity group.
- **parental level of education:** Educational qualification of the parents.
- **lunch:** Standard or free/reduced lunch.
- **test preparation course:** Whether the student completed the test preparation course.
- **math percentage:** Mathematics score.
- **reading score percentage:** Reading score.
- **writing score percentage:** Writing score.

The dataset contains 1,000 student records.

## 6. Data Cleaning and Preprocessing

The following preprocessing operations are performed:

1. Load the dataset using Pandas.
2. Remove the unnecessary `Unnamed: 0` column.
3. Check for missing values.
4. Identify and remove duplicate records.
5. Remove rows containing missing values.
6. Create additional features for analysis.

### Feature Engineering

**Total Score:**

Total score is calculated by adding the three subject scores.

`total_score = math + reading + writing`

**Average Score:**

The average score is calculated by dividing the total score by three.

`average_score = total_score / 3`

**Pass Status:**

A student is classified as Pass if they score at least 40% in all three subjects. Otherwise, the student is classified as Fail.

## 7. Exploratory Data Analysis (EDA)

The project performs the following analyses:

### A. Statistical Analysis

Calculates:
- Mean
- Median
- Standard deviation
- Minimum score
- Maximum score

These statistics help understand the overall performance and variation in student scores.

### B. Group-wise Performance Analysis

Compares average subject scores and overall performance based on:

- Gender
- Lunch type
- Parental education
- Test preparation course
- Race/ethnicity

### C. Score Distribution Analysis

Uses histograms to examine the distribution of Mathematics, Reading, and Writing scores.

### D. Correlation Analysis

Uses a correlation matrix and heatmap to examine relationships between subject scores.

Correlation values range from -1 to +1:

- +1 indicates a perfect positive relationship.
- 0 indicates no linear relationship.
- -1 indicates a perfect negative relationship.

### E. Pass Percentage Analysis

Calculates:
- Total number of students.
- Number of students who passed.
- Number of students who failed.
- Overall pass percentage.
- Pass percentage across different student groups.

### F. Students Requiring Additional Support

Identifies students scoring below 40% in each subject and calculates their percentage in the dataset.

## 8. Visualizations

The following visualizations are generated and saved in the `outputs/` directory:

| Visualization | Purpose |
|---|---|
| Histograms | Understand score distributions |
| Boxplots | Compare subject scores across groups |
| Correlation heatmap | Examine relationships between subjects |
| Pass-rate bar charts | Compare pass percentages across student groups |

## 9. Key Findings

The correlation analysis shows strong positive relationships between all three subjects.

- Mathematics and Reading: 0.8176
- Mathematics and Writing: 0.8026
- Reading and Writing: 0.9546

Reading and Writing have the strongest correlation, indicating that students who perform well in Reading tend to perform well in Writing.

Students scoring below 40%:

- Reading: 26 students (2.6%)
- Writing: 32 students (3.2%)

The project also compares average performance and pass percentages across demographic and educational groups to identify patterns that may help understand academic performance.

## 10. Installation and Execution

### Prerequisites

- Python 3.x
- pip

### Step 1: Clone the Repository

```bash
git clone <your-github-repository-url>
```

### Step 2: Navigate to the Project Directory

```bash
cd student_performance_analysis
```

### Step 3: Install Required Libraries

```bash
pip install pandas matplotlib seaborn
```

### Step 4: Run the Python Program

```bash
python main.py
```

The program performs the analysis and saves the generated visualizations inside the `outputs/` directory.

## 11. Conclusion

This project demonstrates how Exploratory Data Analysis can be used to understand student academic performance.

By analyzing subject scores, demographic factors, test preparation, and score correlations, the project identifies patterns associated with academic outcomes.

The findings can help educators better understand student performance and identify areas where additional academic support may be beneficial.

## 12. Author

**Student Performance Analysis Project**

Developed using Python as a Data Analysis / Exploratory Data Analysis project.