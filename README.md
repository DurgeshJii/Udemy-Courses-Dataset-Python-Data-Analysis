# Udemy-Courses-Dataset-Python-Data-Analysis
A complete data analysis project performed using Python + Pandas on the Udemy Courses Dataset. This project explores subjects, pricing, subscriber patterns, timestamps, and course-level insights.

📁 Project Overview

This dataset contains thousands of Udemy courses from multiple categories such as:

Web Development

Business Finance

Graphic Design

Musical Instruments 

Day 5 Project

The goal of the project was to practice real-world data cleaning, exploration, and insight extraction.

🔍 Key Analysis Performed
✔ 1. Unique Subjects

Identified all distinct subjects offered on Udemy.
data.subject.unique() → 4 key subjects 

Day 5 Project

✔ 2. Subject with Maximum Courses

Web Development (1200+ courses) had the highest count.
data.subject.value_counts() 

Day 5 Project

✔ 3. Free Courses

Filtered all courses where is_paid == False.
Returned 300+ free courses across categories. 

Day 5 Project

✔ 4. Paid Courses

Filtered all is_paid == True courses for further analysis.
Used for pricing insights. 

Day 5 Project

✔ 5. Top Selling Courses

Sorted by num_subscribers to find top-selling courses.
Top course: Learn HTML5 Programming From Scratch (268,923 subscribers) 

Day 5 Project

✔ 6. Least Selling Courses

Identified courses with zero subscribers using ascending sort. 

Day 5 Project

✔ 7. Graphic Design Courses < Rs.100

Filtered based on subject and price conditions.
Resulted in 700+ rows. 

Day 5 Project

✔ 8. Python-Related Courses

Used string search for “Python” → Found 29 courses. 

Day 5 Project

✔ 9. Courses Published in 2015

Converted timestamp → added a 'Year' column → extracted 2015 courses (1000+ rows).
pd.to_datetime() + .dt.year 

Day 5 Project

✔ 10. Max Subscribers per Level

Grouped by 'level' → extracted highest subscribers:

All Levels: 268,923

Beginner: 161,029

Intermediate: 29,167

Expert: 5,172 

Day 5 Project

🛠 Tech Stack

Python

Pandas

Jupyter Notebook

Data Cleaning

Exploratory Data Analysis

📌 How to Run
pip install pandas
python analysis.py

📽 Project Files

PDF Report (Day 5 Project)

Python code

Udemy Dataset CSV
