import random
bot = ["snake", "water", "gun"]

print("Welcome to Snake water gun game")
print("[E] to end")

while True:
    player = input(f"Choose between{bot}: ").lower()
    if player == "e":
        break
    if player not in bot:
        print("Invalid choice")
        continue
    output = random.choice(bot)
    print("Bot chooses", output)    
    if player == output:
        print("Its a tie")        
    elif (player == "snake" and output  == "water") or \
         (player == "gun" and output  == "snake") or \
         (player == "water" and output  == "gun"):
        print("You win!")
    
    else:
        print("you lose!")