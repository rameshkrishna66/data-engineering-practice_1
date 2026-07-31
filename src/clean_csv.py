import pandas as pd

df = pd.read_csv("../Data/customers.csv")

null_count = df["email"].isna().sum()

df["email"] = df["email"].fillna("unknown@example.com")

print(f"Fixed {null_count} null email records")

df.to_csv("../Output/cleaned_customers.csv", index=False)

print("Output generated successfully") 
