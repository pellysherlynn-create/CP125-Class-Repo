# Lab 04 Exercise 2: Judges' Final Score
def calculate_final_score(scores):

    if len(scores) < 3:
        return 0
 
    valid_sum = sum(scores) - max(scores) - min(scores)

    final_score = valid_sum / (len(scores) - 2)
    
    return final_score
