from scipy.stats import ttest_ind

def perform_ttest(df, group_column, value_column):

    groups = df[group_column].unique()

    if len(groups) == 2:
        group1 = df[df[group_column] == groups[0]][value_column]
        group2 = df[df[group_column] == groups[1]][value_column]

        result = ttest_ind(group1, group2)

        print("\nT-Test Result:")
        print(result)
    else:
        print("T-Test requires exactly 2 groups.")