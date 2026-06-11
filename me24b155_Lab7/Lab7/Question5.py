import pandas as pd
import matplotlib.pyplot as plt

sales_data = {
    "Month": ["Jan", "Feb", "Mar", "Apr", "May"],
    "Product_A": [120, 150, 170, 160, 180],
    "Product_B": [90, 110, 130, 120, 140],
    "Product_C": [60, 80, 100, 95, 105]
}

#a
df = pd.DataFrame(sales_data)
print(df)
print("---------------------------------")

# b
df_sum = df.sum(numeric_only=True)
print(df_sum)

# c
plt.bar(df.columns[1:],df_sum)
plt.show()