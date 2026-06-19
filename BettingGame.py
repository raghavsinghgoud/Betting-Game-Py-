'''BETTING GAME'''
import numpy as np
import time

Answers = []
answers= np.random.randint(1,5,6)

def Time(sec):
    time.sleep(sec)

def Designing(str_val):
    width = 60
    print('+'+'-'*width +'+')
    print('|'+' '*width+'|')
    print(f'| \033[1m{str_val.center(width-2):<{width-2}}\033[0m|')
    print('|'+' '*width+'|')
    print('+'+'-'*width +'+')
    Time(1)

def Notice(str_val1, str_val2,str_val3,str_val4,str_val5,str_val6,str_val7):
    width = 110
    print('+'+'-'*width +'+')
    print('|'+' '*width+'|')
    print(f'| \033[1m{str_val1.center(width-1):<{width-1}}\033[0m|')
    print(f'| {str_val2.ljust(width-1):<{width-1}}|')
    print(f'| {str_val3.ljust(width-1):<{width-1}}|')
    print(f'| {str_val4.ljust(width-1):<{width-1}}|')
    print(f'| {str_val5.ljust(width-1):<{width-1}}|')
    print(f'| {str_val6.ljust(width-1):<{width-1}}|')
    print(f'| {str_val7.center(width-2):<{width-2}}|')
    print('|'+' '*width+'|')
    print('+'+'-'*width +'+')
    Time(2.5)

def Question(str_val1, str_val2,str_val3,str_val4,str_val5):
    global score
    score = 0
    for i in range(6):
        width = 70
        print('+'+'-'*width +'+')
        print('|'+' '*width+'|')
        print(f'| {str_val1.ljust(width-1):<{width-1}}|')
        print('|'+' '*width+'|')
        print(f'| {str_val2.ljust(width-1):<{width-1}}|')
        print(f'| {str_val3.ljust(width-1):<{width-1}}|')
        print(f'| {str_val4.ljust(width-1):<{width-1}}|')
        print(f'| {str_val5.ljust(width-1):<{width-1}}|')
        print('|'+' '*width+'|')
        print('+'+'-'*width +'+')
        while True:
            try:
                while True:
                    Answer = int(input())
                    if Answer in range(1,5):
                        break
                    else:
                        print("Invalid option!")
                        print("Please choose from given options:")
                        continue
                break
                    
            except : 
                print("Not a correct option!")
                print("Please choose from given options:")
                continue
        Answers.append(Answer)
        if Answers[i] == answers[i]:
            print("Correct!")
            print("YOU EARNED TWO POINTS!")
            score+= 2
        else:
            print("Wrong!")
            print("You lost a point")
            score -=1
        print("Correct answer is: "+str(answers[i]))
        print('+'+'-'*width +'+')
        Time(1)
    Time(1)

def Result(str_val1, str_val2,str_val3):
    Time(1)
    width = 60
    print('+'+'-'*width +'+')
    print('|'+' '*width+'|')
    print(f'| {str_val1.center(width-1):<{width-1}}|')
    print(f'| \033[1m{str_val2.center(width-2):<{width-2}}\033[0m|')  
    print(f'| {str_val3.center(width-1):<{width-1}}|')  
    print('|'+' '*width+'|')
    print('+'+'-'*width +'+')

Designing("WELCOME TO THE BETTING GAME!🏏")

Notice("HERE ARE THE RULES OF OUR GAME!","1. Once the game is started you will recieve a question.","2. Guess the result of next balls being played in cricket following all cricket rules.",'3. You must answer the question by choosing one option from given four.','4. If your answer is correct you will gain 2 point, else you will loss 1 point.','5. You will recieve the result at the end of an over(6 balls).','GOOD LUCK!😀')

while True:
    choice = input("Type 'y' to play or 'n' to exit: ")
    choice= choice.lower()
    if choice == 'y':
        break
    elif choice == 'n':
        Designing("Thanks for playing!😀")
        Time(1)
        exit()
    else:
        print("Invalid option!")
        print("Please choose from given options:")
        continue
Time(1)

Question("What will be the result of next ball?",'(1) "Wicket"','(2) "Six or Four"','(3) "One/Two/Three"','(4) "Dot ball"')

print('Your answers are: '+str(Answers)) #Your answers
print('The correct answers are: '+str(answers)) # answer-key

Result(f"Your score is: {score}","Thanks for playing!😀","See you again!!!")