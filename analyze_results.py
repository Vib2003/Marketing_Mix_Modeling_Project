import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import statsmodels.api as sm

# Load dataset
df = pd.read_csv('Advertising.csv')

# Define X and y
X = df[['TV', 'radio', 'newspaper']]
y = df['sales']

# Add constant
X = sm.add_constant(X)

# Fit OLS model
model = sm.OLS(y, X).fit()

# Print summary
print(model.summary())

# Plot coefficients
coef = model.params[1:]  # skip constant
plt.figure(figsize=(6,4))
sns.barplot(x=coef.index, y=coef.values)
plt.ylabel('Coefficient Value')
plt.title('Channel Contribution to Sales')
plt.show()
