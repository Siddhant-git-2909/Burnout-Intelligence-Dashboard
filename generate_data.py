import csv
import random

# File name
filename = "students_5000.csv"

# Column headers
headers = ["StudentID", "LoginCount", "LateSubmissions", "MissedAssignments", "AvgMarks", "Attendance", "QuizAttempts"]

with open(filename, mode='w', newline='') as file:
    writer = csv.writer(file)
    writer.writerow(headers)
    
    for i in range(1, 5001):
        student_id = f"STU{str(i).zfill(4)}"
        
        # Random distribution logic
        # 60% Normal, 25% Warning, 15% High Risk
        rand_val = random.random() 
        
        if rand_val < 0.15:
            # 🔴 HIGH RISK PATTERN (Score usually > 6)
            login = random.randint(1, 6)
            late = random.randint(3, 6)
            missed = random.randint(2, 5)
            marks = random.randint(30, 55)
            attendance = random.randint(40, 65)
            quiz = random.randint(0, 1)
            
        elif rand_val < 0.40:
            # 🟡 WARNING PATTERN (Score usually 4-6)
            # Moderate engagement, some defaults
            login = random.randint(7, 12)
            late = random.randint(1, 3)
            missed = random.randint(0, 2)
            marks = random.randint(56, 75)
            attendance = random.randint(66, 80)
            quiz = random.randint(1, 3)
            
        else:
            # 🟢 NORMAL PATTERN (Score < 4)
            # High engagement, low defaults
            login = random.randint(15, 35)
            late = random.randint(0, 1)
            missed = 0
            marks = random.randint(76, 100)
            attendance = random.randint(81, 100)
            quiz = random.randint(3, 6)
            
        writer.writerow([student_id, login, late, missed, marks, attendance, quiz])

print(f"✅ {filename} generated successfully with 5000 records!")
print("📊 Distribution: ~15% High Risk, ~25% Warning, ~60% Normal.")