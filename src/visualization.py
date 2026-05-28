import matplotlib.pyplot as plt
import seaborn as sns

def plot_histogram(df):
    df.hist(figsize=(10,8))
    plt.tight_layout()
    plt.savefig("reports/charts/histogram.png")
    plt.show()

def plot_heatmap(df):
    plt.figure(figsize=(10,6))

    numeric_df = df.select_dtypes(include=['number'])

    sns.heatmap(
        numeric_df.corr(),
        annot=True,
        cmap="coolwarm"
    )

    plt.title("Correlation Heatmap")
    plt.savefig("reports/charts/heatmap.png")
    plt.show()

def plot_boxplot(df):
    plt.figure(figsize=(12,6))

    numeric_df = df.select_dtypes(include=['number'])

    sns.boxplot(data=numeric_df)

    plt.xticks(rotation=45)
    plt.title("Boxplot")
    plt.savefig("reports/charts/boxplot.png")
    plt.show()


# import matplotlib.pyplot as plt
# import seaborn as sns

# def plot_histogram(df):

#     numeric_df = df.select_dtypes(include=['number'])

#     numeric_df.hist(figsize=(10,8))

#     plt.tight_layout()

#     plt.savefig("reports/charts/histogram.png")

#     plt.show()


# def plot_heatmap(df):

#     numeric_df = df.select_dtypes(include=['number'])

#     plt.figure(figsize=(8,6))

#     sns.heatmap(
#         numeric_df.corr(),
#         annot=True,
#         cmap="coolwarm"
#     )

#     plt.title("Correlation Heatmap")

#     plt.savefig("reports/charts/heatmap.png")

#     plt.show()


# def plot_boxplot(df):

#     numeric_df = df.select_dtypes(include=['number'])

#     plt.figure(figsize=(10,6))

#     sns.boxplot(data=numeric_df)

#     plt.title("Boxplot")

#     plt.xticks(rotation=45)

#     plt.savefig("reports/charts/boxplot.png")

#     plt.show()