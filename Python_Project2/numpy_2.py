import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

patients = ['Aman', 'Riya', 'Karan', 'Neha', 'Rahul',
            'Priya', 'Ankit', 'Sneha', 'Rohit', 'Pooja']
age = [25, 32, 45, 60, 28, 55, 40, 35, 65, 22]
treatment_cost = [5000, 8000, 12000, 20000, 6000,
                  15000, 10000, 7000, 25000, 4000]
days_admitted = [2, 4, 7, 10, 3, 8, 5, 3, 12, 2]
recovery = [90, 85, 75, 60, 95, 70, 80, 88, 55, 98]

#1. Convert all numerical lists (age, treatment_cost, days_admitted, and recovery) into NumPy arrays.
# patients = np.array(patients)
# age = np.array(age)
# treatment_cost = np.array(treatment_cost)
# days_admitted = np.array(days_admitted)
# recovery = np.array(recovery)

#2.Calculate the average age of all patients.
# print(np.average(age))

#3.Find the maximum and minimum treatment costs.
# print(np.max(treatment_cost))
# print(np.min(treatment_cost))

#4. Calculate the total treatment cost of all patients.
# print(np.sum(treatment_cost))

#5.Calculate the average recovery percentage.
# print(np.average(recovery))

#6.Find the patients whose recovery percentage is greater than 80%.
# recovery = np.array(recovery)
# most_Recovery = np.where(recovery > 80)
# print(most_Recovery)

#7.Find the patients who were admitted for more than 5 days.
# days_admitted = np.array(days_admitted)
# most_admitted = np.where(days_admitted > 5)
# print(most_admitted)

# days_admitted = np.array(days_admitted)
# most_admitted = days_admitted > 5
# print(days_admitted[most_admitted])

#8.Calculate the standard deviation of treatment costs.
treatment_cost = np.array(treatment_cost)
print(np.std(treatment_cost))

#9.print patients who's recovy greater than 80
# patients = np.array(patients)
# recovery = np.array(recovery)
# most_Recovery = np.where(recovery > 80)
# print(patients[most_Recovery])