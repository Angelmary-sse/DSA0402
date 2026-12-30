import numpy as np

student_scores = np.array([
    [85, 90, 78, 80],
    [90, 85, 88, 75],
    [80, 95, 82, 85],
    [95, 88, 90, 90]
])

average_scores = np.mean(student_scores, axis=0)

subjects = ["Math", "Science", "English", "History"]

for subject, avg in zip(subjects, average_scores):
    print(subject, ":", avg)

highest = np.argmax(average_scores)
print("Highest Average Subject:", subjects[highest])
