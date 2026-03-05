def add_grade(student, subject, grade):
    student["grades"][subject] = grade
    
    return student

student = {
    "name": "Abror",
    "grades": {
        "math": 90,
        "english": 75
    }
}

print(add_grade(student, "PE", 10))