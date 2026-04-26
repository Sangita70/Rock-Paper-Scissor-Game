def user_input():
    return input("\nEnter rock/paper/scissors: ").lower()


def show(u, c, r):
    print("You:", u)
    print("Computer:", c)

    if r == "user":
        print("Winner: You")
    elif r == "computer":
        print("Winner: Computer")
    else:
        print("Winner: Draw")