import random
from itertools import count

from game_data import data
import art

def play_again():
    while True:
        decision = input("Would you like to play again (y for yes and n for no)?: ")
        if decision.lower() == "n":
            print("Thank you for playing my game!")
            return False
        elif decision.lower() == "y":
            return True
        else:
            print("Unable to read your answer, please try again.")

def random_celeb():
    num = random.randint(0,len(data)-1)
    name = data[num]['name']
    follower_count = data[num]['follower_count']
    message = f"{name}, a {data[num]['description']} from {data[num]['country']}"
    return follower_count, message

def compare(a,b):
    if a > b:
       answer =  "A"
    elif a < b:
        answer = "B"
    else:
        answer = "draw"
    return answer

def game():
    game_on = True
    print(art.logo)
    while game_on:
        still_alive = True
        score = 0
        follower_a, message_a = random_celeb()
        while still_alive:
            print(f"Compare A: {message_a}")
            print(art.vs)
            follower_b, message_b = random_celeb()
            print(f"Compare B: {message_b}")
            answer = compare(follower_a,follower_b)
            while True:
                user_answer = input("Who has more followers? Type 'A' or 'B': ")
                if user_answer.upper() == "A" or user_answer.upper() == "B":
                    break
                else:
                    print("Unable to read your answer, please try again.")
            if answer == "draw":
                print("JOKER! It's a draw!(do not worry you did not loose.)")
            else:
                if answer.upper() == user_answer.upper():
                    print("You are correct!")
                    score += 1
                    if answer.upper() == "B":
                        message_a = message_b
                        follower_a = follower_b
                else:
                    print("Sorry, you lost!")
                    print(f"Score = {score}")
                    still_alive = False
        game_on = play_again()



game()
