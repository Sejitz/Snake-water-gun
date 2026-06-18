import random
choice = ["snake", "water", "gun"]
print("Snake Water Gun game 🐍💧🔫, choose between", choice)
print("[Q] to quit")

p_point = 0
b_point = 0
while True:
    player = input("Your Choice: ").lower()
    if player == "q":
        break
    if player not in choice:
        print("Invalid choice! \n")
        continue
    
    bot = random.choice(choice)
    print("Bot chooses: ", bot)
    
    if player == bot:
        print("Its a tie! \n")
    elif (player == "snake" and bot == "water") or \
         (player == "water" and bot == "gun") or \
         (player == "gun" and bot == "snake"):
        print("You win!! \n")
        p_point +=1
    else:
        print("You lose!!! \n")
        b_point +=1
    print(f"player score {p_point}")
    print(f"bot score    {b_point} \n")