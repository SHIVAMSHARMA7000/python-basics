# to update score and store it in a file
import random
def game():
    print("you are playing a game !!!!! ")
    score = random.randint(1,45)
    print(f"your score is {score}")
    
    with open("highscore.txt") as f:
        highscore = f.read()
        if(highscore != ""):
            highscore = int(highscore)
        else: 
            highscore = 0
        if(score>highscore):
            with open("highscore.txt","w") as f :
                f.write(str(score))
        return score
    
game()
        
