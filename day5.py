import pandas as pd

# Load Dataset
data = pd.read_csv("Udemy Dateset.csv")

# View random sample
print(data.sample(5))

# 1. Different subjects offered on Udemy
print(data.subject.unique())

# 2. Subject with maximum number of courses
print(data.subject.value_counts())

# 3. Show all free courses
print(data[data.is_paid == False])

# 4. Show all paid courses
print(data[data.is_paid == True])

# 5. Top selling courses (highest number of subscribers)
print(data.sort_values('num_subscribers', ascending=False))

# 6. Least selling courses
print(data.sort_values('num_subscribers', ascending=True))

# 7. Graphic Design courses OR price below 100
print(data[(data.subject == 'Graphic Design') | (data.price <= '100')])

# 8. List all Python-related courses
print(len(data[data.course_title.str.contains('Python')]))

# 9. Courses published in the year 2015
print(data.dtypes)

# Convert published_timestamp to datetime
data['published_timestamp'] = pd.to_datetime(data.published_timestamp)

# Create a Year column
data['Year'] = data['published_timestamp'].dt.year

# Filter 2015 courses
print(data[data.Year == 2015])

# 10. Max number of subscribers for each level
print(data.groupby('level')['num_subscribers'].max())

# Full groupby with max aggregation on all columns
print(data.groupby('level').max())
