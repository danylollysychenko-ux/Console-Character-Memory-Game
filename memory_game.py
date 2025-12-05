import os
import csv
import random
import string
import sys
import time
import msvcrt
from datetime import datetime

def generate_random_string(string_length):
    """Generates random string for the user"""
    chars = string.ascii_uppercase

    result = ''.join(random.choice(chars) for _ in range(string_length))

    return result

def clear_screen():
    """Clears the screen after the string is shown"""
    if os.name == 'nt': # Check if the operating system is Windows
        os.system('cls')
        
    else: # Assume it's a POSIX-compliant system (Linux, macOS, etc.)
        os.system('clear')

def wait_time():
    """Allows the user to see the string for 5 seconds"""
    time.sleep(5)

def print_greeting():
    """Greets the user with a welcoming message"""
    print("Welcome to the Console Character Memory Game !")
    enter = input("Press Enter when you are ready to begin... \n")
    return enter

file_path = "highscores.csv"
def print_leaderboard(file_path):
    """Prints the top ten leaderboard"""
    scores = []
    if os.path.exists(file_path):
        with open(file_path, "r") as file:
            next(file)
            reader = csv.reader(file)
            for row in reader:
                if len(row) >= 2:
                    name = row[0]
                    score = int(float(row[1]))
                    scores.append((score, name))

        scores.sort(reverse=True, key = lambda x: x[0])
        scores = scores[:10]

        print("#" * 30)
        print("# Place | Score | Name       #")
        print("#"+ "-"* 28 + "#")
        
        place = 1
        for score, name in scores:
            print(f"# {str(place).ljust(5)}| {str(score).ljust(6)}| {name.ljust(10)}  #")
            place += 1
        print("#" * 30)

    else:
        print(f"No {file_path} file located.")

def save_score(file_path, name, score):
    """Saves the scores into a csv file"""
    scores = []

    if os.path.exists(file_path):
        with open(file_path, "r") as file:
            reader = csv.reader(file)
            next(reader)
            for row in reader:
                scores.append((row[0], int(float(row[1]))))

    scores.append((name, score))

    scores.sort(key=lambda x: x[1], reverse= True)

    scores = scores[:10]

    with open(file_path, "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["name", "score"])

        for n, s in scores:
            writer.writerow([n, s])

def user_game_choice_condtitions(user_choice):
    """Handles the user decision at the beginning of the game"""
    while True:
        if user_choice == "p":
            user_name = input("Enter your name --> ").lower().strip()
            return user_name

        elif user_choice == "q":
            print("Have a nice day.")
            sys.exit()

        else:
            print("Invalid option.\nTry again.")
            user_choice = input(f"Press \"p\" to play, or \"q\" to quit --> ").lower().strip()
            
def show_string(answer):
    """Shows the user the string to memorize"""
    print("Memorize this string:\n")
    print(f"   {answer}")
    wait_time()
    clear_screen()
    while msvcrt.kbhit(): 
        msvcrt.getch()

def answer_from_user(length_of_string):
    """Handles the answer"""
    print(f"Round with {length_of_string} characters.")
    print("Type the string you saw (order matters).")
    user_answer = input("Your answer: ").strip().upper()
    return user_answer

def get_point_values(start_time, end_time):
    """Point value calculated"""
    time_difference = end_time - start_time
    total_difference = time_difference.total_seconds()

    second_difference = 10 - total_difference
    if second_difference <= 0:
        points = 0
    else:
        points = int(second_difference * 10)
    return total_difference, points

def handle_correct(start_time, end_time, total):
    """Handles the correct answer"""
    print("You got it right!")
    total_difference, points = get_point_values(start_time, datetime.now())
    print(f"It took you {round(total_difference, 2)} seconds.")
    print(f"You scored {int(round(points, 0))} points this round")
    total += points
    print(f"Total points so far: {int(round(total, 0))}")
    
    return total

def handle_wrong(answer, total):
    """Handles the wrong answer"""
    print("You got it wrong.")
    print(f"The correct string was: {answer}")
    print(f"Your final score is: {int(round(total, 2))}.")
    return total

def check_file():
    """Checks if the file exists"""
    scores = []

    if os.path.exists(file_path):
        with open(file_path, "r") as file:
            next(file)
            reader = csv.reader(file)
            for row in reader:
                scores.append(int(float(row[1])))

    return scores

def leader_board_handling(scores, total):
    """Handles the leaderboard in the csv file"""
    if len(scores) < 10 or total > min(scores):
        all_scores = scores + [total]
        all_scores.sort(reverse=True)
        top_ten = all_scores[:10]
        rank = top_ten.index(total) + 1

        print(f"Congratulations, your score of {int(total)} ranked #{rank} in the top ten!")
        user_name = input("Enter name: ").lower().strip()
        print("High scores have been updated and saved.\n")
        save_score(file_path, user_name, int(total))
    
    else:
        print(f"Your score of {total} didn't make it on the leaderboard.\n")

def start_of_game():
    """Start of the game"""
    while True:
        user_choice = input(f"Press \"p\" to play, or \"q\" to quit --> ").lower().strip()
        user_game_choice_condtitions(user_choice)
        break

def handle_user_answer(length_of_string):
    """Shows the user and answer and also handles the answer from the user"""
    answer = generate_random_string(length_of_string)
    show_string(answer)
    time1 = datetime.now()
    user_answer = answer_from_user(length_of_string)
    return user_answer, time1, answer

def answer_conditions(user_answer, answer, time1, total, length_of_string):
    """Handles the conditions for the answer"""
    if user_answer == answer:
        total = handle_correct(time1, datetime.now(), total)
        length_of_string += 1
        enter = input("Press Enter to advance to the next round... ")


    else:
        print()
        handle_wrong(answer, total)
        scores = check_file()
        leader_board_handling(scores, total)
        print_leaderboard(file_path)
        print()
        user_choice = input(f"Press \"p\" to play, or \"q\" to quit --> ").lower().strip()
        user_game_choice_condtitions(user_choice)
    return length_of_string, total

def main():
    """Main function where everything is put together"""
    length_of_string = 5
    total = 0
    start_of_game()

    print_greeting()

    while True:
        user_answer, time1, answer = handle_user_answer(length_of_string)
        length_of_string, total = answer_conditions(user_answer, answer, time1, total, length_of_string)

if __name__ == "__main__":   
    main()