import random
def getchoices():
    player_choice=input("Enter the choice(rock, paper, scissors)--")
    options=["rock","paper","scissors"]
    computer_choice=random.choice(options)
    choice={"player":player_choice,"computer":computer_choice}
    return choice

def check_winner(player,computer):
    print(f"you chose {player},computer chose {computer}")
    
    if player==computer:
        return "its a tie"
    elif player=="rock":
        if computer=="paper":
         return "paper stops rock! You LOST"
        else:
         return "rock smashes scissors! You WON"
    elif player=="paper":
        if computer=="rock":
            return "paper stops rock! You WON"
        else:
            return "scissors cut paper! You LOST"
    elif player=="scissors":
        if computer=="paper":
           return "scissors cut paper! You WON"
        else:
            return "paper stops rock! You LOST"
choices=getchoices()        
result=check_winner(choices["player"],choices["computer"])        
print(result)            
         
    
    