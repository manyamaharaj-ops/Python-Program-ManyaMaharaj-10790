import pandas as pd
import numpy as np

# Create sales dataset
data = {
    "Order_ID": range(1, 19),
    "Product": [
        "Laptop", "Mouse", "Keyboard", "Laptop",
        "Monitor", "Mouse", "Keyboard", "Laptop",
        "Monitor", "Mouse", "Laptop", "Keyboard",
        "Monitor", "Mouse", "Laptop", "Keyboard",
        "Monitor", "Mouse"
    ],
    "Category": [
        "Electronics", "Accessories", "Accessories",
        "Electronics", "Electronics", "Accessories",
        "Accessories", "Electronics", "Electronics",
        "Accessories", "Electronics", "Accessories",
        "Electronics", "Accessories", "Electronics",
        "Accessories", "Electronics", "Accessories"
    ],
    "Quantity": [
        2, 5, 3, 1, 2, 4, 3, 1, 2,
        5, 2, np.nan, 3, 4, 1, 2, 3, 5
    ],
    "Price": [
        50000, 500, 1000, 50000, 12000,
        500, 1000, 50000, 12000, 500,
        50000, 1000, 12000, 500, 50000,
        1000, 12000, 500
    ]
}

df = pd.DataFrame(data)

# Add missing value
df.loc[4, "Price"] = np.nan

# Display original data
print("Original Sales Data:")
print(df)

# Check missing values
print("\nMissing Values:")
print(df.isnull().sum())

# Remove duplicate records
df = df.drop_duplicates()

# Fill missing values
df["Quantity"] = df["Quantity"].fillna(
    df["Quantity"].mean()
)

df["Price"] = df["Price"].fillna(
    df["Price"].mean()
)

# Calculate total sales
df["Total_Sales"] = df["Quantity"] * df["Price"]

# Group data by category
category_sales = df.groupby("Category")[
    "Total_Sales"
].sum()

# Display cleaned data
print("\nCleaned Sales Data:")
print(df)

# Display category-wise sales
print("\nCategory Wise Sales:")
print(category_sales)

# Display total revenue
print("\nTotal Revenue:", df["Total_Sales"].sum())

# Save cleaned data
df.to_csv("cleaned_sales.csv", index=False)

print("\nCleaned data saved successfully!")
