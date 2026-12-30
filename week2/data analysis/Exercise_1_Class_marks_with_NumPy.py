# Array of 3 students x 4 subjects
# Average per student and per subject
# Highest mark in the whole table
# How many marks are below 40?
# Bonus: add 5 grace marks, capped at 100 (np.minimum)
import numpy as np 
import pandas as pd

scores=np.array([
    [78,85,90,72],
    [35,50,42,38],
    [92,88,95,98],
])

# average per student
average_per_student=scores.mean(axis=1).round(1)
print(average_per_student)

# # average per subject
average_per_subject=scores.mean(axis=0).round(1)
print(average_per_subject)

# # maximum score
print(f"Max marks: {scores.max()}")


# marks are below 40

below=scores<40
scores[below]


print(f"Below 40: {below.sum()}")


new_score=np.minimum(scores+5,100)

print(f"Grace row 1: {new_score[0]}")