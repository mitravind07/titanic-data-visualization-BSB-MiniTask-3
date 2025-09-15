import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

df = pd.read_csv("titanic.csv")

plt.figure(figsize=(6,4))
sns.countplot(data=df, x='survived', hue='sex')
plt.title('Survival Count by Sex')
plt.xlabel('Survived (0 = No, 1 = Yes)')
plt.tight_layout()
plt.savefig('survival_by_sex.png')
plt.close()

# Age distribution by survival using histplot
plt.figure(figsize=(6,4))
sns.histplot(data=df, x='age', hue='survived', multiple='stack', bins=20)
plt.title('Age Distribution by Survival (stacked)')
plt.tight_layout()
plt.savefig('age_hist_by_survival.png')
plt.close()

plt.figure(figsize=(6,4))
sns.boxplot(data=df, x='survived', y='fare')
plt.title('Fare by Survival')
plt.tight_layout()
plt.savefig('fare_box_by_survival.png')
plt.close()

plt.figure(figsize=(6,4))
sns.violinplot(data=df, x='pclass', y='age')
plt.title('Age Distribution by Passenger Class')
plt.tight_layout()
plt.savefig('age_violin_by_pclass.png')
plt.close()

plt.figure(figsize=(8,6))
num_df = df.select_dtypes(include=['number'])
corr = num_df.corr()
sns.heatmap(corr, annot=True, fmt='.2f')
plt.title('Correlation Matrix (numeric)')
plt.tight_layout()
plt.savefig('correlation_heatmap.png')
plt.close()

print('Plots generated.')
