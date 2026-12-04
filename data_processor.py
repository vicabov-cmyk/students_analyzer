def process_data(df):
    subjects = ["python", "sql", "html", "mathematics"]

    df["average_score"] = df[subjects].mean(axis=1)

    return df

def get_performance(score):
    if score >= 90:
        return "Excellent"
    elif score >= 75:
        return "Good"
    elif score >= 60:
        return "Satisfactory"
    else:
        return "Poor"

def add_performance(df):
    df["performance"] = df["average_score"].apply(get_performance)
    return df

def check_duplicates(df):
    print("Duplicates:", df.duplicated().sum())

def split_groups(df):
    group_a = df[df["group"] == "A"]
    group_b = df[df["group"] == "B"]

    print("Group A:")
    print(group_a)

    print("Group B:")
    print(group_b)
