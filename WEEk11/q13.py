#   4.3.10 LAB Evaluating students' results
class StudentsDataException(Exception):
    pass
class WrongLine(StudentsDataException):
    pass
class FileEmpty(StudentsDataException):
    pass

def eval(filename):
    grades = {}

    try:
        with open(filename, 'r') as file:
            for line in file:
                parts = line.strip().split()
                if len(parts) != 3:
                    raise WrongLine()
                
                name, surname, grade = parts

                fullname = name + ' ' + surname

                try:
                    grade = float(grade)
                except ValueError:
                    raise WrongLine()
                
                grades[fullname] = grades.get(fullname, 0.0) + grade

            for student in sorted(grades.keys()):
                print(f"{student} {grades[student]}")

    except (FileNotFoundError, StudentsDataException, Exception) as e:
        print(f"Error: {e}")

eval('grades.txt')