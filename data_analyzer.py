import matplotlib.pyplot as plt
import pandas as pd
def filter_students(df):
    print("Average score > 85:")
    print(df[df["average_score"] > 85])
    subjects = ["python", "sql", "html", "mathematics"]

    print("Score below 60:")
    print(df[(df[subjects] < 60).any(axis=1)])
    print("Attendance below 80:")
    print(df[df["attendance"] < 80])
    print("Sorted students:")
    print(df.sort_values("average_score", ascending = False))
    print("Top 3 students:")
    print(df.sort_values("average_score", ascending = False).head(3))
    print("Students aged 18 - 20 with score above 80:")
    print(df[(df["age"] >= 18) &
             (df["age"] <= 20) &
             (df["average_score"] > 80)])
def statistics(df):
    subjects = ["python", "sql", "html", "mathematics"]
    print("Mean:")
    print(df[subjects].mean())
    print("Median:")
    print(df[subjects].median())
    print("Mode:")
    print(df[subjects].mode())
    print("Minimum:")
    print(df[subjects].min())
    print("Maximum:")
    print(df[subjects].max())
    print("Standard deviation:")
    print(df[subjects].std())
    print("Variance:")
    print(df[subjects].var())
    print("Quartiles:")
    print(df[subjects].quantile([0.25, 0.75]))
def create_report(df):
    subjects = ["python", "sql", "html", "mathematics"]

    report = {
        "total_students": len(df),
        "total_groups": df["group"].nunique(),
        "average_score": df["average_score"].mean(),
        "best_subject": df[subjects].mean().idxmax(),
        "hardest_subject": df[subjects].mean().idxmin(),
        "best_student": df.loc[df["average_score"].idxmax(), "name"],
        "average_attendance": df["attendance"].mean()

    }

    pd.DataFrame([report]).to_csv(
        "output/students_report.csv", index=False
    )

def compare_groups(df):
    print("Average score by group:")
    print(df.groupby("group")["average_score"].mean())

def plot_groups(df):
    df.groupby("group")["average_score"].mean().plot(kind="bar")
    plt.title("Average score by group")
    plt.xlabel("Group")
    plt.ylabel("Average score")
    plt.savefig("output/groups.png")
    plt.show()

def plot_subjects(df):
    subjects = ["python", "sql", "html", "mathematics"]
    df[subjects].mean().plot(kind="bar")
    plt.title("Average score by subject")
    plt.xlabel("Subject")
    plt.ylabel("Average score")
    plt.savefig("output/subjects.png")
    plt.show()

def plot_performance(df):
    df["performance"].value_counts().plot(
        kind="pie", autopct="%1.1f%%"
    )
    plt.title("Student performance")
    plt.ylabel("")
    plt.savefig("output/performance.png")
    plt.show()



