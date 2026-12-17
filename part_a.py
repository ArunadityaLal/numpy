import pandas as pd
import matplotlib.pyplot as plt

employees_df = pd.read_csv('employees.csv', skipinitialspace=True)
departments_df = pd.read_csv('departments.csv', skipinitialspace=True)

employees_df = employees_df.drop_duplicates()

employees_df = employees_df.sort_values(by='Salary', ascending=False)

merged_df = pd.merge(employees_df, departments_df, on='DeptID', how='inner')
print("Merged & Sorted DataFrame:")
print(merged_df)

dept_counts = merged_df['Department'].value_counts()
print("\nDepartment-wise Employee Count:")
print(dept_counts)

plt.figure(figsize=(6, 6))
plt.pie(dept_counts, labels=dept_counts.index, autopct='%1.1f%%', startangle=140)
plt.title('Department-wise Employee Distribution')
plt.tight_layout()
plt.show()

plt.figure(figsize=(10, 6))
plt.bar(merged_df['Name'], merged_df['Salary'], color='steelblue')
plt.xlabel('Employee Name')
plt.ylabel('Salary')
plt.title('Employee Salary Distribution')
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

merged_df.to_excel('merged_employees.xlsx', index=False)
print("\nSaved merged data to merged_employees.xlsx")
