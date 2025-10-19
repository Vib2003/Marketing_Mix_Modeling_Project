import pandas as pd
import statsmodels.api as sm

# Load dataset
df = pd.read_csv("Advertising.csv")

# Define independent (X) and dependent (y) variables
X = df[["TV", "radio", "newspaper"]]
y = df["sales"]

# Add constant to model
X = sm.add_constant(X)

# Fit OLS regression model
model = sm.OLS(y, X).fit()

# Print summary
print(model.summary())
