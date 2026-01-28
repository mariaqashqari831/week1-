"""
Day 4 Activity: Parse nested dictionaries (student database).
Tasks:
1) Get Alice's AI301 grade
2) Calculate Bob's GPA (weighted by credits)
3) Find all students in CS101
4) Get average grade across all courses
5) Find student with highest GPA
"""
import pandas as pd

students = {
    "S001": {
        "name": "Alice Chen",
        "courses": {
            "CS101": {"grade": 92, "credits": 3},
            "MATH201": {"grade": 88, "credits": 4},
            "AI301": {"grade": 95, "credits": 3},
        },
        "advisor": "Dr. Smith",
    },
    "S002": {
        "name": "Bob Lee",
        "courses": {
            "CS101": {"grade": 85, "credits": 3},
            "MATH201": {"grade": 90, "credits": 4},
        },
        "advisor": "Dr. Patel",
    },
}

#1
x=students['S001']['courses']['AI301']['grade']
print(x)

#2
#GPA = مجموع (الدرجة * الساعات) \ مجموع الساعات 
for courses in students.values():
    courses = students["S002"]["courses"].values()

total_points = sum(c["grade"] * c["credits"] for c in courses)  #احسب نقاط المادة وبعدين اضيفها للمجموع  
total_credits = sum(c["credits"] for c in courses)

gpa = total_points / total_credits
print(gpa)


#3

CS101_students = []
for student in students.values(): # لف على كل الطلاب 
    if 'CS101' in student ['courses'] : # تحقق اذا 101 كان موجود في الكورس 
        CS101_students.append(student['name']) # اذا تحقق هذا الشرط خذ فقط الاسم على شكل قائمة 
print(CS101_students) 


#4  
#حساب متوسط الدرجات لجميع الطلاب 

total = 0 # مثل العدادات 
count = 0

for student in students.values(): # لف على الطلاب 
    for course in student["courses"].values(): #لف على المواد 
        total += course["grade"] #اجمع الدرجات 
        count += 1 #اعد المواد 

average = total / count #اطلع المتوسط 