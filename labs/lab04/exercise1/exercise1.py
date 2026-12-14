# Lab 04 Exercise 1: Above the Class Average
def count_above_average(marks):
    if len(marks) == 0:
        return 0
    total = len(marks)
    total_score = (sum(marks))
    average = total_score/total
    above_average = 0
    for item in marks :
        if item > average:
          above_average +=1
    return above_average

marks = [60, 80, 70, 90]
print (count_above_average(marks))