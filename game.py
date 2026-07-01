print("Welcome!!!\nYour mission is to find the treasure.")
choice1= input("Where do you wanna go?/nleft or right").lower()
if choice1=="right":
    choice2= input('''You got it right!
    Now There's a river in front of you, there may come a boat if you wait?
    wait or swim?
    ''').lower()
    if choice2=="wait":
        choice3=input('''Alright, a boat takes you to the other side?
        \nNow where to go: right, left or front, choose path?''').lower()
        if choice3=="front":
            choice4= input('''
            Right choice! Now there are three doors in front of you: red , blue and green.
            Choose one of them:
            ''')
        else:
            print("A beast eats you. Game over!")
    else:
        print(":( you drowned...Game over!")
    
else:
    print("You fall into a pit... Game over! :(/score:1/5")