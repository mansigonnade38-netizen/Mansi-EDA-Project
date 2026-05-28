from src.load_data import load_dataset
from src.data_cleaning import check_missing_values
from src.visualization import (
    plot_histogram,
    plot_heatmap,
    plot_boxplot
)

# Load dataset
df = load_dataset("data/dataset.csv")

# Show dataset
print(df.head())

# Missing values
check_missing_values(df)

# Visualizations
plot_histogram(df)
plot_heatmap(df)
plot_boxplot(df)