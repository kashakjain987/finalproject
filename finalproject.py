
# GLOBAL HAPPINESS REPORT ANALYSIS
# Data Analytics Final Project


import os
import warnings

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px

warnings.filterwarnings("ignore")



# 1. PROJECT SETUP (SAME FOLDER AS SCRIPT)


BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_FILE = os.path.join(BASE_DIR, "happiness.csv")
OUTPUT_DIR = os.path.join(BASE_DIR, "output")

os.makedirs(OUTPUT_DIR, exist_ok=True)
sns.set_theme(style="whitegrid")

print("=" * 60)
print("       GLOBAL HAPPINESS REPORT ANALYSIS")
print("=" * 60)



# 2. LOAD DATASET


if not os.path.exists(DATA_FILE):
    raise FileNotFoundError(
        f"Dataset not found at: {DATA_FILE}\n"
        "Make sure 'happiness.csv' is in the exact same folder as this Python script."
    )

try:
    df = pd.read_csv(DATA_FILE, encoding="utf-8-sig")
except UnicodeDecodeError:
    df = pd.read_csv(DATA_FILE, encoding="latin1")

if df.empty:
    raise ValueError("The dataset is empty.")

# Remove extra spaces from column names
df.columns = df.columns.str.strip()

print("\nDataset Loaded Successfully!")
print("Original Dataset Shape:", df.shape)

# 3. DATA CLEANING


def normalize_column(column):
    return "".join(
        character.lower()
        for character in str(column)
        if character.isalnum()
    )


column_lookup = {
    normalize_column(column): column
    for column in df.columns
}

column_aliases = {
    "Country": [
        "country",
        "countryname",
        "countryregion"
    ],
    "Year": [
        "year",
        "reportyear"
    ],
    "Happiness Score": [
        "lifeladder",
        "ladderscore",
        "happinessscore",
        "score",
        "happiness"
    ],
    "GDP per Capita": [
        "loggdppercapita",
        "explainedbyloggdppercapita",
        "gdppercapita",
        "gdp"
    ],
    "Social Support": [
        "socialsupport",
        "explainedbysocialsupport"
    ],
    "Healthy Life Expectancy": [
        "healthylifeexpectancyatbirth",
        "healthylifeexpectancy",
        "explainedbyhealthylifeexpectancy"
    ],
    "Freedom": [
        "freedomtomakelifechoices",
        "freedom",
        "explainedbyfreedomtomakelifechoices"
    ],
    "Generosity": [
        "generosity",
        "explainedbygenerosity"
    ],
    "Perceptions of Corruption": [
        "perceptionsofcorruption",
        "corruption",
        "explainedbyperceptionsofcorruption"
    ],
    "Positive Affect": [
        "positiveaffect"
    ],
    "Negative Affect": [
        "negativeaffect"
    ],
    "Region": [
        "region",
        "regionalindicator"
    ]
}

rename_columns = {}

for standard_name, aliases in column_aliases.items():
    for alias in aliases:
        if alias in column_lookup:
            original_name = column_lookup[alias]
            if original_name not in rename_columns:
                rename_columns[original_name] = standard_name
            break

df.rename(columns=rename_columns, inplace=True)

# Check essential columns
if "Country" not in df.columns:
    raise ValueError("Country column not found. Please check your dataset.")

if "Happiness Score" not in df.columns:
    raise ValueError(
        "Happiness Score column not found. "
        "Expected Life Ladder, Ladder score, or Happiness Score."
    )

# Clean Country column
df["Country"] = df["Country"].astype(str).str.strip()
df = df[df["Country"].ne("") & df["Country"].ne("nan")]

# Convert numeric columns
numeric_columns = [
    "Year",
    "Happiness Score",
    "GDP per Capita",
    "Social Support",
    "Healthy Life Expectancy",
    "Freedom",
    "Generosity",
    "Perceptions of Corruption",
    "Positive Affect",
    "Negative Affect"
]

for column in numeric_columns:
    if column in df.columns:
        df[column] = pd.to_numeric(df[column], errors="coerce")

# Remove rows without essential information
df.dropna(subset=["Country", "Happiness Score"], inplace=True)

# Remove duplicate records
duplicate_columns = ["Country"]
if "Year" in df.columns:
    duplicate_columns.append("Year")

df.drop_duplicates(subset=duplicate_columns, keep="first", inplace=True)
df.reset_index(drop=True, inplace=True)

if df.empty:
    raise ValueError("No valid records remain after cleaning.")

# Save cleaned dataset
df.to_csv(os.path.join(OUTPUT_DIR, "cleaned_happiness_data.csv"), index=False)

print("\nData Cleaning Completed!")
print("Cleaned Dataset Shape:", df.shape)
print("\nMissing Values:")
print(df.isnull().sum())



# 4. EXPLORATORY DATA ANALYSIS (EDA)


print("\n" + "=" * 60)
print("EXPLORATORY DATA ANALYSIS")
print("=" * 60)

print("\nFirst Five Records:")
print(df.head())

print("\nDataset Information:")
df.info()

print("\nStatistical Summary:")
print(df.describe(include="all"))

print("\nTotal Countries:", df["Country"].nunique())

if "Year" in df.columns and df["Year"].notna().any():
    years = sorted(df["Year"].dropna().astype(int).unique().tolist())
    print("\nYears Available:", years)



# 5. HAPPIEST COUNTRIES


if "Year" in df.columns and df["Year"].notna().any():
    latest_year = df["Year"].max()
    latest_data = df[df["Year"] == latest_year].copy()
    print("\nLatest Year:", int(latest_year))
else:
    latest_data = df.copy()

# Top 10 happiest countries
top_10 = latest_data.nlargest(10, "Happiness Score")

print("\nTOP 10 HAPPIEST COUNTRIES")
print(top_10[["Country", "Happiness Score"]].to_string(index=False))
top_10.to_csv(os.path.join(OUTPUT_DIR, "top_10_happiest.csv"), index=False)

# Bottom 10 countries
bottom_10 = latest_data.nsmallest(10, "Happiness Score")

print("\n10 COUNTRIES WITH LOWEST HAPPINESS SCORES")
print(bottom_10[["Country", "Happiness Score"]].to_string(index=False))
bottom_10.to_csv(os.path.join(OUTPUT_DIR, "bottom_10_countries.csv"), index=False)



# 6. VISUALIZATION 1: TOP 10 HAPPIEST COUNTRIES


plt.figure(figsize=(12, 7))
sns.barplot(data=top_10, x="Happiness Score", y="Country", palette="viridis")
plt.title("Top 10 Happiest Countries", fontsize=16)
plt.xlabel("Happiness Score")
plt.ylabel("Country")
plt.tight_layout()
plt.savefig(os.path.join(OUTPUT_DIR, "top_10_happiest.png"), dpi=300)
plt.show()
plt.close()



# 7. VISUALIZATION 2: HAPPINESS SCORE DISTRIBUTION


plt.figure(figsize=(10, 6))
sns.histplot(data=latest_data, x="Happiness Score", bins=20, kde=True)
plt.title("Distribution of Happiness Scores", fontsize=16)
plt.xlabel("Happiness Score")
plt.ylabel("Number of Countries")
plt.tight_layout()
plt.savefig(os.path.join(OUTPUT_DIR, "happiness_distribution.png"), dpi=300)
plt.show()
plt.close()



# 8. VISUALIZATION 3: CORRELATION HEATMAP


available_numeric = [
    column for column in numeric_columns
    if column in df.columns and df[column].notna().sum() > 1
]

if len(available_numeric) >= 2:
    correlation = df[available_numeric].corr()

    plt.figure(figsize=(12, 9))
    sns.heatmap(
        correlation,
        annot=True,
        cmap="coolwarm",
        fmt=".2f",
        linewidths=0.5
    )
    plt.title("Correlation Between Happiness Factors", fontsize=16)
    plt.tight_layout()
    plt.savefig(os.path.join(OUTPUT_DIR, "correlation_heatmap.png"), dpi=300)
    plt.show()
    plt.close()

    print("\nCorrelation with Happiness Score:")
    print(correlation["Happiness Score"].sort_values(ascending=False))

    correlation.to_csv(os.path.join(OUTPUT_DIR, "correlation_matrix.csv"))



# 9. VISUALIZATION 4: GDP VS HAPPINESS


if "GDP per Capita" in df.columns and df["GDP per Capita"].notna().sum() > 1:
    plt.figure(figsize=(10, 6))
    sns.regplot(
        data=df,
        x="GDP per Capita",
        y="Happiness Score",
        scatter_kws={"alpha": 0.5}
    )
    plt.title("GDP per Capita vs Happiness Score", fontsize=16)
    plt.xlabel("Log GDP per Capita")
    plt.ylabel("Happiness Score")
    plt.tight_layout()
    plt.savefig(os.path.join(OUTPUT_DIR, "gdp_vs_happiness.png"), dpi=300)
    plt.show()
    plt.close()



# 10. VISUALIZATION 5: SOCIAL SUPPORT VS HAPPINESS


if "Social Support" in df.columns and df["Social Support"].notna().sum() > 1:
    plt.figure(figsize=(10, 6))
    sns.regplot(
        data=df,
        x="Social Support",
        y="Happiness Score",
        scatter_kws={"alpha": 0.5}
    )
    plt.title("Social Support vs Happiness Score", fontsize=16)
    plt.xlabel("Social Support")
    plt.ylabel("Happiness Score")
    plt.tight_layout()
    plt.savefig(os.path.join(OUTPUT_DIR, "social_support_vs_happiness.png"), dpi=300)
    plt.show()
    plt.close()



# 11. VISUALIZATION 6: LIFE EXPECTANCY VS HAPPINESS


if "Healthy Life Expectancy" in df.columns and df["Healthy Life Expectancy"].notna().sum() > 1:
    plt.figure(figsize=(10, 6))
    sns.regplot(
        data=df,
        x="Healthy Life Expectancy",
        y="Happiness Score",
        scatter_kws={"alpha": 0.5}
    )
    plt.title("Life Expectancy vs Happiness Score", fontsize=16)
    plt.xlabel("Healthy Life Expectancy")
    plt.ylabel("Happiness Score")
    plt.tight_layout()
    plt.savefig(os.path.join(OUTPUT_DIR, "life_expectancy_vs_happiness.png"), dpi=300)
    plt.show()
    plt.close()



# 12. VISUALIZATION 7: FREEDOM VS HAPPINESS


if "Freedom" in df.columns and df["Freedom"].notna().sum() > 1:
    plt.figure(figsize=(10, 6))
    sns.regplot(
        data=df,
        x="Freedom",
        y="Happiness Score",
        scatter_kws={"alpha": 0.5}
    )
    plt.title("Freedom vs Happiness Score", fontsize=16)
    plt.xlabel("Freedom to Make Life Choices")
    plt.ylabel("Happiness Score")
    plt.tight_layout()
    plt.savefig(os.path.join(OUTPUT_DIR, "freedom_vs_happiness.png"), dpi=300)
    plt.show()
    plt.close()



# 13. VISUALIZATION 8: REGIONAL ANALYSIS


if "Region" in df.columns and latest_data["Region"].notna().any():
    regional_data = (
        latest_data.dropna(subset=["Region"])
        .groupby("Region")["Happiness Score"]
        .mean()
        .sort_values(ascending=False)
        .reset_index()
    )

    if not regional_data.empty:
        print("\nAverage Happiness by Region:")
        print(regional_data.to_string(index=False))

        plt.figure(figsize=(12, 7))
        sns.barplot(data=regional_data, x="Happiness Score", y="Region", palette="magma")
        plt.title("Average Happiness Score by Region", fontsize=16)
        plt.tight_layout()
        plt.savefig(os.path.join(OUTPUT_DIR, "regional_happiness.png"), dpi=300)
        plt.show()
        plt.close()

        regional_data.to_csv(os.path.join(OUTPUT_DIR, "regional_analysis.csv"), index=False)
else:
    print("\nRegional analysis skipped: The dataset does not contain a Region column.")



# 14. VISUALIZATION 9: HAPPINESS TREND OVER YEARS


if "Year" in df.columns and df["Year"].notna().any():
    yearly_data = (
        df.groupby("Year")["Happiness Score"]
        .mean()
        .reset_index()
        .dropna()
        .sort_values("Year")
    )

    if len(yearly_data) > 1:
        plt.figure(figsize=(12, 6))
        sns.lineplot(data=yearly_data, x="Year", y="Happiness Score", marker="o")
        plt.title("Global Happiness Trend Over the Years", fontsize=16)
        plt.xlabel("Year")
        plt.ylabel("Average Happiness Score")
        plt.tight_layout()
        plt.savefig(os.path.join(OUTPUT_DIR, "yearly_happiness_trend.png"), dpi=300)
        plt.show()
        plt.close()

        yearly_data.to_csv(os.path.join(OUTPUT_DIR, "yearly_trend.csv"), index=False)
    else:
        print("\nYearly trend skipped: Not enough different years in the dataset.")



# 15. INTERACTIVE VISUALIZATION USING PLOTLY


if "GDP per Capita" in latest_data.columns:
    plotly_df = latest_data.dropna(subset=["GDP per Capita", "Happiness Score"]).copy()

    use_size = None
    if "Social Support" in plotly_df.columns:
        valid_support = plotly_df["Social Support"].notna() & (plotly_df["Social Support"] > 0)
        if valid_support.any():
            plotly_df = plotly_df[valid_support]
            use_size = "Social Support"

    use_color = (
        "Region"
        if ("Region" in plotly_df.columns and plotly_df["Region"].notna().any())
        else None
    )

    if not plotly_df.empty:
        fig = px.scatter(
            plotly_df,
            x="GDP per Capita",
            y="Happiness Score",
            hover_name="Country",
            size=use_size,
            color=use_color,
            title="Interactive GDP vs Happiness Analysis",
            labels={
                "GDP per Capita": "Log GDP per Capita",
                "Happiness Score": "Happiness Score"
            }
        )

        fig.write_html(os.path.join(OUTPUT_DIR, "interactive_happiness_chart.html"))
        fig.show()



# 16. INDIA HAPPINESS ANALYSIS


india_data = latest_data[
    latest_data["Country"].str.strip().str.casefold() == "india"
]

if not india_data.empty:
    india_score = india_data["Happiness Score"].iloc[0]
    india_rank = latest_data["Happiness Score"].rank(method="min", ascending=False)
    rank = india_rank.loc[india_data.index[0]]

    print("\nINDIA HAPPINESS ANALYSIS")
    print("India Happiness Score:", round(float(india_score), 3))
    print("India Rank in Available Dataset:", int(rank))
else:
    print("\nIndia data is not available in the dataset.")



# 17. FINAL PROJECT SUMMARY


print("\n" + "=" * 60)
print("             PROJECT SUMMARY")
print("=" * 60)

print("Total Records Analyzed:", len(df))
print("Total Countries:", df["Country"].nunique())
print("Average Happiness Score:", round(df["Happiness Score"].mean(), 2))
print("Highest Happiness Score:", round(df["Happiness Score"].max(), 2))
print("Lowest Happiness Score:", round(df["Happiness Score"].min(), 2))
print("\nOutput files are saved in:", OUTPUT_DIR)
print("\nPROJECT EXECUTED SUCCESSFULLY!")
print("=" * 60)