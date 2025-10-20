import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load data
df = pd.read_csv('../data/telecom_churn.csv')

# Basic cleaning
print(f"Dataset shape: {df.shape}")
print(f"Churn rate: {df['Churn'].value_counts(normalize=True)}")

# Churn by contract type
contract_churn = df.groupby('Contract')['Churn'].value_counts(normalize=True).unstack()
print("\nChurn by Contract Type:")
print(contract_churn)

# Tenure distribution for churned vs retained
fig, ax = plt.subplots(figsize=(10, 6))
df[df['Churn']=='Yes']['tenure'].hist(alpha=0.5, label='Churned', bins=30)
df[df['Churn']=='No']['tenure'].hist(alpha=0.5, label='Retained', bins=30)
plt.xlabel('Tenure (months)')
plt.ylabel('Count')
plt.title('Tenure Distribution: Churned vs Retained')
plt.legend()
plt.savefig('../visuals/tenure_distribution.png', dpi=150, bbox_inches='tight')
plt.show()
