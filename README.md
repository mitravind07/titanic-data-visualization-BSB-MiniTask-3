# Titanic Dataset Visualizations

This project uses the Titanic dataset (open-source on Kaggle) to create meaningful visualizations using **Seaborn** and **Matplotlib**.

## Dataset Description
The dataset contains information about passengers on the Titanic, including:
- `survived`: Survival (0 = No, 1 = Yes)
- `pclass`: Passenger class (1, 2, 3)
- `sex`: Gender of passenger
- `age`: Age in years
- `fare`: Fare paid for ticket
- `embarked`: Port of embarkation

## Visualizations

### 1. Survival Count by Sex
![Survival by Sex](survival_by_sex.png)

Observation: Females had a significantly higher survival rate compared to males.

---

### 2. Age Distribution by Survival (Stacked Histogram)
![Age by Survival](age_hist_by_survival.png)

Observation: Younger passengers had a relatively higher chance of survival compared to older groups.

---

### 3. Fare by Survival (Box Plot)
![Fare Box Plot](fare_box_by_survival.png)

Observation: Survivors generally paid higher fares, suggesting that class and fare influenced survival chances.

---

### 4. Age Distribution by Passenger Class (Violin Plot)
![Age by Class](age_violin_by_pclass.png)

Observation: 1st-class passengers tend to be older, while 3rd-class passengers show a wider spread of younger ages.

---

### 5. Correlation Matrix (Numeric Features)
![Correlation Heatmap](correlation_heatmap.png)

Observation: Fare and Pclass are strongly correlated; Fare also shows a mild positive correlation with survival.

## How to Run
1. Install dependencies: `pip install pandas seaborn matplotlib`
2. Run the script:
   ```bash
   python3 titanic_visualizations.py
   ```
3. Plots will be saved as `.png` files.

## Insights Summary
- Gender played a major role in survival, with women more likely to survive.  
- Younger passengers were more likely to survive than older passengers.  
- Higher fare (1st class) passengers had a survival advantage.  
- Passenger class, fare, and survival are interrelated.  

