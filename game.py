print("Welcome!!!\nYour mission is to find the treasure.")
choice1= input("Where do you wanna go?\nleft or right\n").lower()
if choice1=="right":
    choice2= input('''You got it right!
    Now There's a river in front of you, there may come a boat if you wait?
    \nwait or swim?
    ''').lower()
    if choice2=="wait":
        choice3=input('''Alright, a boat takes you to the other side?
        \nNow where to go: right, left or front, choose path?\n''').lower()
        if choice3=="front":
            choice4= input('''
            Right choice! Now there are three doors in front of you: red , blue and green.
            Choose one of them:\n
            ''').lower()
            if choice4=="red" or choice4== "blue":
                print("There was fire behind the door,Game over!")
            elif  choice4== "green":
                print("Hurrah! :) You won...\nYour score is 5/5")
            else:
                print("Wrong input,you lost progress...\nGame over!\nScore=0/5")
        else:
            print("A beast eats you. Game over!\nScore=3/5")
    else:
        print(":( you drowned...Game over! \nScore=2/5 ")
    
else:
    print("You fall into a pit... Game over! :(/nScore=1/5")