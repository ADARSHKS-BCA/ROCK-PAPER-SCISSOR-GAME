import random

def play():
    user = input("What's your choice? 'r' for rock, 'p' for paper, 's' for scissors: ")
    computer = random.choice(['r', 'p', 's'])

    while user not in['r','p','s']:
        print("INVALID ENTRY TRY AGAIN")
        user = input("Invalid! Enter 'r', 'p', or 's': ")

    print(f"Computer chose: {computer}")

    if user == computer:
        return "It's a tie!"

    if is_win(user, computer):
        return "You won!"

    return "You lost!"

def is_win(player, opponent):
    # r > s, s > p, p > r
    if (player == "r" and opponent == "s") \
       or (player == "s" and opponent == "p") \
       or (player == "p" and opponent == "r"):
        return True
    return False
while True:
 print(play())
 choice=input("ENTER YES TO CONTINUE AND NO TO EXIT->")
 if choice!= "yes":
     print(" THANK YOU FOR PLAYING THE GAME ")
     break
