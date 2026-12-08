# 🌍 Global Happiness Report Analysis

## 📌 Project Overview

The **Global Happiness Report Analysis** is a Python-based Data Analytics project that analyzes happiness levels across different countries around the world.

The project explores how various social and economic factors, such as GDP per capita, social support, healthy life expectancy, freedom, generosity, and perceptions of corruption, are associated with happiness scores.

Using Python libraries like Pandas, NumPy, Matplotlib, Seaborn, and Plotly, the project performs data cleaning, exploratory data analysis (EDA), statistical analysis, and data visualization.

## 🎯 Objectives

- Analyze happiness scores across different countries.
- Identify the top 10 happiest countries.
- Identify countries with the lowest happiness scores.
- Study the relationship between GDP and happiness.
- Analyze the impact of social support and healthy life expectancy.
- Explore the relationship between freedom and happiness.
- Compare happiness levels across different regions, when regional data is available.
- Understand global happiness trends over different years.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Programming language |
| Pandas | Data manipulation and cleaning |
| NumPy | Numerical calculations |
| Matplotlib | Data visualization |
| Seaborn | Statistical visualization |
| Plotly | Interactive visualizations |

## 📂 Project Structure

```text
Global_Happiness_Analysis/
│
├── dataset/
│   └── happiness.csv
│
├── output/
│   ├── cleaned_happiness_data.csv
│   ├── top_10_happiest.csv
│   ├── bottom_10_countries.csv
│   ├── correlation_matrix.csv
│   ├── top_10_happiest.png
│   ├── happiness_distribution.png
│   ├── correlation_heatmap.png
│   ├── gdp_vs_happiness.png
│   ├── social_support_vs_happiness.png
│   ├── life_expectancy_vs_happiness.png
│   ├── freedom_vs_happiness.png
│   ├── regional_happiness.png
│   ├── yearly_happiness_trend.png
│   └── interactive_happiness_chart.html
│
├── finalproject.py
├── requirements.txt
└── README.md
```

## 📊 Dataset Description

The project uses the World Happiness Report dataset.

The dataset contains country-wise happiness information and various factors associated with quality of life.

### Important Dataset Attributes

- Country: Name of the country.
- Year: Year of the observation.
- Life Ladder: Happiness score.
- Log GDP per capita: Economic condition indicator.
- Social Support: Availability of social support.
- Healthy Life Expectancy: Expected healthy lifespan.
- Freedom: Freedom to make life choices.
- Generosity: Generosity indicator.
- Perceptions of Corruption: Perceived corruption indicator.

**Dataset File:** `happiness.csv`

## ⚙️ Installation and Setup

### Step 1: Install Python

Download and install Python from:

https://www.python.org/downloads/

### Step 2: Open the Project

Open the `Global_Happiness_Analysis` folder in Visual Studio Code.

### Step 3: Install Required Libraries

Open the VS Code terminal and execute:

```bash
pip install pandas numpy matplotlib seaborn plotly
```

Alternatively, install all dependencies using:

```bash
pip install -r requirements.txt
```

### Step 4: Add Dataset

Download the World Happiness Report dataset and save it as:

```text
dataset/happiness.csv
```

### Step 5: Run the Project

Execute the following command:

```bash
python main.py
```

## 📈 Data Analysis and Visualization

The project generates the following visualizations:

1. **Top 10 Happiest Countries:** Displays countries with the highest happiness scores.
2. **Happiness Score Distribution:** Shows the distribution of happiness scores.
3. **Correlation Heatmap:** Represents relationships between numerical variables.
4. **GDP vs Happiness:** Analyzes the relationship between economic conditions and happiness.
5. **Social Support vs Happiness:** Examines the association between social support and happiness.
6. **Life Expectancy vs Happiness:** Studies the relationship between healthy life expectancy and happiness.
7. **Freedom vs Happiness:** Examines the association between freedom and happiness.
8. **Regional Happiness Analysis:** Compares average happiness across regions when available.
9. **Yearly Happiness Trend:** Shows changes in average happiness scores over time.
10. **Interactive Visualization:** Provides an interactive GDP and happiness comparison using Plotly.

## 📁 Output

After successful execution, the project generates:

- Cleaned dataset.
- Top 10 happiest countries.
- Bottom 10 countries.
- Correlation matrix.
- Statistical analysis.
- Graphs and charts.
- Interactive HTML visualization.
- India happiness analysis, if India is present in the dataset.

All generated files are stored in the `output` folder.

## 🔍 Conclusion

The Global Happiness Report Analysis project provides insights into happiness levels across different countries by examining important social and economic indicators.

Through data cleaning, exploratory data analysis, correlation analysis, and visualization, the project helps identify patterns and relationships between happiness and factors such as GDP, social support, freedom, and healthy life expectancy.

This project demonstrates the practical application of Python and data analytics techniques in understanding real-world datasets.

**Note:** The analysis identifies associations between variables and does not establish cause-and-effect relationships.

## 👩‍💻 Skills Demonstrated

- Python Programming
- Data Cleaning
- Data Preprocessing
- Exploratory Data Analysis (EDA)
- Statistical Analysis
- Data Visualization
- Correlation Analysis
- Working with Real-World Datasets

---
