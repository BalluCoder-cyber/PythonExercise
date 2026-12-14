import pandas as pd
import numpy as np

data = {

    "Student_ID": [1001,1002,1003,1004,1005,
                  1006,1007,1008,1009,1010,
                  1011,1012,1013,1014,1015],

    "Name" : ["Rahul","Golu","Riya","Mansi","Ankesh",
              "Kajal","Sachin","Abhishek","Maya","Namrata",
              "Shital","Divya","Vivek","Armaan","Jaya"],

    "Department" : ["CSE","IT","EC","ME","CSE",
                    "IT","EC","ME","CSE","IT"
                    "EC","EC","ME","CSE","ME"],

    # "Gender" : ["male","male","female","female","male"
    #             "female","male","male","female","female"
    #             "female","female","male","male","female"],


    "Gender": ["male","male","female","female","male",
               "female","male","male","female","female",
               "female","female","male","male","female"],


    "Age" : [28,33,25,88,90,
             44,22,66,77,88,
             55,90,46,37,22],

    "Attendance" : [85,45,67,87,90,
                    34,67,89,98,99,
                    66,44,77,88,94],

    "Internal_Marks" : [66,99,97,96,98,
                        95,94,92,91,90,
                        56,78,87,76,88],

    "Practical_Marks" : [23,26,28,29,28,
                         26,25,28,27,29,
                         22,26,28,29,28],

    "Assignment_Marks" : [15,16,17,18,19,
                          15,16,17,18,19,
                          15,16,17,18,19],

    "CGPA" : [9.8,9.7,8.7,6.9,7.9,
              9.3,8.7,8.7,6.9,7.9,
              5.8,6.7,8.7,6.9,7.9
              ],

    "Aptitude_Marks" : [76,56,78,98,23,
                        34,65,78,94,34,
                        33,55,65,76,78],

    "Coding_Score"  : [99,98,96,95,93,
                       99,98,96,95,93,
                       99,98,96,95,93,
                       ],      

    "Communication_Score" : [78,79,76,89,90,
                             88,69,96,99,90,
                             68,69,76,89,90,
                             ],

    "Placement_Status" : ["placed","not-placed","placed","placed","not-placed",
                          "placed","not-placed","placed","placed","not-placed",
                          "placed","not-placed","placed","placed","not-placed",
                          ]                                                                                                                                                          
}


df  = pd.DataFrame(data)

#generate student marks using random function.

#Calculate average, median and standard deviation. 
print(np.median("Age"))
