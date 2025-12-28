import pandas as pd
import plotly.express as px

# Load dataset
df = pd.read_csv("Cleaned_Housing_Data.csv")

# Bar Chart
px.bar(df, x="SIZE", y="PRICE", title="Price by BHK").show()

# Scatter Plot
px.scatter(df, x="TOTAL_SQFT", y="PRICE", title="Price vs Area").show()

# Box Plot
px.box(df, y="PRICE", title="Price Distribution").show()

# Histogram
px.histogram(df, x="PRICE", title="Price Frequency").show()

# Pie Chart
px.pie(df, names="AREA_TYPE", title="Area Type Share").show()

# Line Chart
px.line(df, y="PRICE", title="Price Trend").show()
