
from utils import user_score, computer_score
def update(r):
    global user_score,computer_score
    if r=="user":
        print("------------")
        user_score +=1
    elif r=="computer":
        print("------------")
        computer_score +=1
    return user_score, computer_score