# Food Delivery Analytics Challenge

## Project Objective
This project analyzes a food-delivery dataset using Python and Pandas to discover useful insights that can help improve delivery performance. No Machine Learning model is used.

## Project Structure

```text
Food_Delivery_Complete_Project/
│
├── main.py
├── food_delivery_dataset.csv
├── requirements.txt
├── README.md
├── project_output.txt
├── ai_explanation.py
├── .env.example
├── charts/
│   ├── traffic_density.png
│   └── distance_vs_time.png
└── screenshots/
    └── README.txt
```

## Requirements

Install the required Python libraries:

```bash
pip install -r requirements.txt
```

## How to Run

Open the project folder in VS Code and run:

```bash
python main.py
```

The program automatically performs the complete analysis and saves the charts inside the `charts` folder.

---

# A. Load and Understand the Dataset

The program:

- Loads the CSV file using Pandas.
- Displays the complete dataset and sample rows.
- Displays the first 5 and last 5 rows.
- Displays the number of rows and columns.
- Displays all column names.
- Displays data types.
- Checks missing values.
- Checks duplicate records.

### Dataset Result

- Total records: **38,964**
- Original dataset columns: **22**
- Duplicate records found: **0**

---

# B. Data Cleaning

The following cleaning decisions were used:

### 1. Missing Delivery Person Age

Missing values in `Delivery_person_Age` are filled with the column mean.

### 2. Missing Delivery Person Ratings

Missing values in `Delivery_person_Ratings` are filled with the column mean.

### 3. Missing Order Time

Missing values in `Time_Orderd` are filled with:

```text
Unknown
```

### 4. Duplicate Records

Duplicate rows are removed using:

```python
df = df.drop_duplicates()
```

### 5. Extra Spaces

Extra spaces are removed from text columns using `str.strip()`.

### 6. Date Conversion

`Order_Date` is converted into datetime format.

### 7. Delivery Speed

A new column called `delivery_speed_kmph` is created:

```text
Speed = Distance / Time × 60
```

---

# C. Basic Analysis Results

| Analysis | Result |
|---|---:|
| Total Deliveries | 38,964 |
| Average Delivery Time | 26.58 minutes |
| Minimum Delivery Time | 10 minutes |
| Maximum Delivery Time | 54 minutes |
| Average Delivery Distance | 9.77 km |
| Average Delivery Speed | 23.59 km/h |
| Average Delivery Person Rating | 4.63 |
| Average Delivery Person Age | 29.61 years |

---

# D. Competition Questions

## Q1 – Traffic Impact

**Question:** Which road traffic condition has the highest average delivery time?

### Answer

**Jam traffic** has the highest average delivery time:

**31.44 minutes**

The result is calculated programmatically using Pandas `groupby()` and is not hard-coded.

---

## Q2 – Distance Impact

**Question:** How does delivery distance affect delivery time?

### Answer

The correlation between delivery distance and delivery time is:

**0.322**

This is a positive correlation, meaning that longer delivery distances generally increase delivery time.

---

## Q3 – Combined Conditions

**Question:** Which combination of weather condition and traffic density has the highest average delivery time?

### Answer

The slowest combination is:

- **Weather:** Fog
- **Traffic:** Jam
- **Average Delivery Time:** 36.89 minutes

---

# E. Visualizations

The project creates two required charts:

## Chart 1

**Average Delivery Time by Traffic Density**

Saved as:

```text
charts/traffic_density.png
```

## Chart 2

**Delivery Distance vs Delivery Time**

Saved as:

```text
charts/distance_vs_time.png
```

Both charts include titles and axis labels.

---

# F. Business Insights

## Insight 1 – Traffic Has a Major Impact

Jam traffic has the highest average delivery time of **31.44 minutes**.

### Business Meaning

The company should improve route planning and delivery scheduling during heavy traffic periods.

---

## Insight 2 – Longer Distance Usually Means More Time

The distance and delivery time correlation is **0.322**, showing a positive relationship.

### Business Meaning

The company can use distance when estimating delivery times and assigning nearby delivery persons.

---

## Insight 3 – Fog and Jam Are the Most Difficult Conditions

Fog weather combined with Jam traffic produces the highest average delivery time of **36.89 minutes**.

### Business Meaning

The company should prepare extra delivery resources and better customer time estimates during difficult weather and traffic conditions.

---

# G. AI-Powered Explanation

The main analysis is performed by Python and Pandas.

An additional file called `ai_explanation.py` is included for optional AI explanation using the OpenAI API.

Important:

- API keys are **not hard-coded**.
- The API key is read from an environment variable.
- The primary data analysis remains Python/Pandas.

To use it:

1. Install the requirements.
2. Set your API key as an environment variable.
3. Run:

```bash
python ai_explanation.py
```

If you do not have an API key, the main project still runs successfully.

---

# Submission Checklist

- [x] Python project
- [x] CSV dataset included
- [x] Dataset loading
- [x] Dataset information displayed
- [x] Missing values investigated
- [x] Data cleaning performed
- [x] Basic statistics calculated
- [x] Three competition questions answered programmatically
- [x] Two visualizations included
- [x] Three business insights included
- [x] AI explanation script included
- [x] requirements.txt included
- [x] README.md included
- [x] Clean folder structure
- [x] Code comments included
- [x] Project output saved

## Conclusion

This project follows the workflow:

**Load → Clean → Analyze → Visualize → Interpret → Explain**

The goal of the project is to turn food-delivery data into useful business decisions using Python and Pandas.
