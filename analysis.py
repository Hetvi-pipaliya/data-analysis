import pandas as pd

# Create sample student data
data = {
    'Name': ['Hetvi', 'Raj', 'Priya', 'Amit', 'Sonal',
             'Karan', 'Neha', 'Rohan', 'Disha', 'Vivek'],
    'Age': [19, 20, 18, 21, 19, 20, 18, 22, 19, 21],
    'Course': ['BSc IT', 'BCA', 'BSc IT', 'BCA', 'BSc IT',
               'BCA', 'BSc IT', 'BCA', 'BSc IT', 'BCA'],
    'Marks': [89, 76, 92, 65, 78, 88, 95, 70, 83, 60],
    'City': ['Surat', 'Ahmedabad', 'Surat', 'Vadodara', 'Surat',
             'Ahmedabad', 'Surat', 'Vadodara', 'Surat', 'Ahmedabad']
}

# Create DataFrame
df = pd.DataFrame(data)

print("=" * 50)
print("      STUDENT DATA ANALYSIS REPORT")
print("=" * 50)

# 1. Show all data
print("\n📋 All Student Records:")
print(df.to_string(index=False))

# 2. Basic stats
print("\n📊 Basic Statistics:")
print(f"Total Students : {len(df)}")
print(f"Average Marks  : {df['Marks'].mean():.2f}")
print(f"Highest Marks  : {df['Marks'].max()}")
print(f"Lowest Marks   : {df['Marks'].min()}")

# 3. Top 3 students
print("\n🏆 Top 3 Students:")
top3 = df.nlargest(3, 'Marks')[['Name', 'Marks', 'Course']]
print(top3.to_string(index=False))

# 4. Course wise average
print("\n📚 Course Wise Average Marks:")
course_avg = df.groupby('Course')['Marks'].mean()
for course, avg in course_avg.items():
    print(f"{course} : {avg:.2f}")

# 5. City wise students
print("\n🏙️ City Wise Student Count:")
city_count = df['City'].value_counts()
for city, count in city_count.items():
    print(f"{city} : {count} students")

# 6. Pass/Fail
df['Result'] = df['Marks'].apply(lambda x: 'Pass ✅' if x >= 70 else 'Fail ❌')
print("\n📝 Pass/Fail Status:")
print(df[['Name', 'Marks', 'Result']].to_string(index=False))

# 7. Save report to CSV
df.to_csv('student_report.csv', index=False)
print("\n💾 Report saved to student_report.csv!")
print("=" * 50)
print("✅ Analysis Complete!")
print("=" * 50)