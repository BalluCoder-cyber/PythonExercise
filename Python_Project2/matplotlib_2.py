import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

data = {
         "patients" :['Aman', 'Riya', 'Karan', 'Neha', 'Rahul',
            'Priya', 'Ankit', 'Sneha', 'Rohit', 'Pooja'],
         "age" : [25, 32, 45, 60, 28, 55, 40, 35, 65, 22],
         "treatment_cost" :[5000, 8000, 12000, 20000, 6000,
                  15000, 10000, 7000, 25000, 4000],
         "days_admitted" : [2, 4, 7, 10, 3, 8, 5, 3, 12, 2],
         "recovery" : [90, 85, 75, 60, 95, 70, 80, 88, 55, 98]
}

df = pd.DataFrame(data)

# 1. Bar Chart – Patient Treatment Cost
# Create a bar chart to display the treatment cost of each patient.

# mycolor = ["red","blue","orange","green","pink","yellow"]
# plt.xlabel("Patients_Name")
# plt.ylabel("Treatment_Cost")
# plt.title("Patient Treatment Cost")
# plt.bar(df["patients"],df["treatment_cost"],color= mycolor)
# plt.legend()
# plt.show()

#2. Pie Chart – Patient Recovery Status
# Create a pie chart to show the proportion of patients in each recovery status (Good and Needs Attention).
# df["recovery_Status"] = np.where(df["recovery"] >= 80,"Good","Need_attention")
# status = df["recovery_Status"].value_counts()
# plt.pie(status, labels=status.index,autopct="%2.2f%%",shadow=True)
# plt.legend()
# plt.show()


#3. Histogram – Patient Age Distribution
# Create a histogram to represent the age distribution of patients.
# plt.hist(df["age"],bins=5,edgecolor="black",color="green")
# plt.xlabel("Age")
# plt.ylabel("No_member")
# plt.legend()
# plt.show()


#4. Scatter Plot – Admission Days vs Treatment Cost
#Create a scatter plot to analyse the relationship between the number of admission days and treatment costs.
# plt.scatter(df["days_admitted"],df["treatment_cost"],c="red",s=100)
# plt.xlabel("No_Days")
# plt.ylabel("Cost")
# plt.title("Admission Days vs Treatment Cost")
# plt.show()

#5. Line Graph – Patient Recovery Percentage
#Create a line graph to display the recovery percentage of each patient.
# plt.plot(df["patients"],df["recovery"],c="red")
# plt.xlabel("Patients")
# plt.ylabel("Recovery %")
# plt.title("Patient Recovery Percentage")
# plt.show()


#PART D: Advanced Challenge – Hospital Data Dashboard

# Create a single dashboard using "plt.subplot()" containing the following four visualizations:
# 1. Patient-wise Treatment Cost – Bar Chart
# 2. Patient Age Distribution – Histogram
# 3. Admission Days vs Treatment Cost – Scatter Plot
# 4. Patient Recovery Status – Pie Chart

# Dashboard Requirements
# - Display all four graphs in a single figure.
# - Give each graph a suitable title.
# - Add appropriate axis labels.
# - Use different colors wherever required.
# - Adjust the spacing between graphs using "plt.tight_layout()".
# - Save the final dashboard as "hospital_dashboard.png".
# - Set the image resolution to "dpi=300".
# - Use "bbox_inches='tight'" while saving the figure.

# plt.figure(figsize=(10, 6))

# # 1. Bar Chart – Patient Treatment Cost
# # Create a bar chart to display the treatment cost of each patient.
# plt.subplot(2, 2, 1)
# mycolor = ["red","blue","orange","green","pink","yellow"]
# plt.xlabel("Patients_Name")
# plt.ylabel("Treatment_Cost")
# plt.title("Patient Treatment Cost")
# plt.bar(df["patients"],df["treatment_cost"],color= mycolor)

# #2. Histogram – Patient Age Distribution
# # Create a histogram to represent the age distribution of patients.
# plt.subplot(2,2,2)
# plt.hist(df["age"],bins=5,edgecolor="black",color="green")
# plt.xlabel("Age")
# plt.ylabel("No_member")
# plt.title("Patient Age Distribution")

# #3. Scatter Plot – Admission Days vs Treatment Cost
# #Create a scatter plot to analyse the relationship between the number of admission days and treatment costs.
# plt.subplot(2,2,3)
# plt.scatter(df["days_admitted"],df["treatment_cost"],c="red",s=100)
# plt.xlabel("No_Days")
# plt.ylabel("Cost")
# plt.title("Admission Days vs Treatment Cost")

# #4. Pie Chart – Patient Recovery Status
# # Create a pie chart to show the proportion of patients in each recovery status (Good and Needs Attention).
# plt.subplot(2,2,4)
# df["recovery_Status"] = np.where(df["recovery"] >= 80,"Good","Need_attention")
# status = df["recovery_Status"].value_counts()
# plt.pie(status, labels=status.index,autopct="%2.2f%%",shadow=True)
# plt.title("Patient Recovery Status")
# plt.legend()

# plt.tight_layout()
# plt.show()


#6. Box Plot – Treatment Cost Analysis
# Create a box plot to analyse the distribution of patient treatment costs.
plt.boxplot(df["treatment_cost"])
plt.show()

print(df["treatment_cost"].median())

