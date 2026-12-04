from data_loader import load_data, explore_data
from data_processor import process_data,add_performance, check_duplicates, split_groups
from data_analyzer import filter_students, statistics, create_report, compare_groups, plot_groups, plot_subjects, plot_performance

df = load_data()

explore_data(df)

df = process_data(df)
df = add_performance(df)
check_duplicates(df)


print(df)
split_groups(df)
filter_students(df)
statistics(df)
create_report(df)
compare_groups(df)
plot_groups(df)
plot_subjects(df)
plot_performance(df)
