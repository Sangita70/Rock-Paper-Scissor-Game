import random
from utils import CHOICES


def computer_choice():
    return random.choice(CHOICES)
def check(u,c):
    if u==c:
        return "draw"
    
    if(u== "rock" and c=="scissors") or \
    (u=="paper" and c=="rock") or \
    (u=="scissors"and c=="paper"):
        return "user"
    return "computer"