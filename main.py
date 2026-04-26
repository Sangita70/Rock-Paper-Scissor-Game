from logic import computer_choice,check
from score import update
from config import *
from utils import CHOICES
print("Game start")



round_no=1
while round_no<=3:
    print("ROUND----->", round_no)

    user=user_input()
    if user not in CHOICES:
        print("Invalid input ! Try again.")
        continue
    computer=computer_choice()
    result=check(user,computer)
    show (user,computer,result)
    user_score, computer_score = update(result)
    round_no+=1
print("\n Final Result")
print("Your Score:",user_score)
print("computer score", computer_score)

if user_score > computer_score:
    print("You Win the Game")
elif computer_score>user_score:
    print("computer Wins the Game")
else:
    print("Match Draw")