student_scores = {
    'Harry': 88,
    'Ron': 78,
    'Hermione': 95,
    'Draco': 75,
    'Neville': 60
}

student_grades = {}
grade = ""
for i in student_scores:
    if student_scores[i] > 90:
        grade = "Outstanding"
    elif student_scores[i] > 80:
        grade = "Exceeds Expectations"
    elif student_scores[i] > 70:
        grade = "Acceptable"
    else:
        grade = "Fail"
    student_grades[i] = grade

    print(student_grades[i])

print("\n\t" + "-" * 40)

coding_terms = {
    "Variable": "A named storage location used to hold data.",
    "Function": "A reusable block of code that performs a specific task.",
    "Loop": "A structure that repeats a block of code multiple times.",
    "List": "An ordered collection of items in Python.",
    "Dictionary": "A collection of key-value pairs used to store related data."
}

coding_terms["List"] = "A List of Groceries"
print(coding_terms)
for i in coding_terms:
    print(i)
    print(coding_terms[i], "\n")

print("\n\t" + "-" * 40)

travel_log = {
    "france": ["Paris", "Lille", "Dij"],
    "spain": ["Barcelona", "Madrid", "Seville"],
    "italy": ["Monza", "Milan", "Roma", "imola"]
}
print(travel_log['spain'])
print(travel_log['spain'][1], "\n")
