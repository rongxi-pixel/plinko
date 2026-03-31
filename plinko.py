import random

money = int(input("How much money you want to start with?"))
slots_list = [110,41,10,5,3,1.5,1,0.5,0.3,0.5,1,1.5,3,5,10,41,110]

def drop():
    slot_position = 0
    path = []
    for row in range(16):
        step = random.randint(0,1)
         #if the random number return a 1 back, we go "right"
        if step == 1:
            slot_position += 1
            path.append("R")
        else:
            path.append("L")
#To see which number it goes in at last
    return(slots_list[slot_position],path)


# showcase the model and the slot of the plinko
def board():
    rows = 18
    print("-------ಠ益ಠ-------:This is the model for 16 row of plinko:-------ಠ益ಠ--------")
    print()
    for i in range(2,rows):
        print("  "*(rows-i), end = " ")
        for j in range(i+1):
            print(" . ", end = " ")
        print()
    print("   110x 41x 10x  5x  3x 1.5x 1x 0.5x 0.3x 0.5x 1x 1.5x 3x 5x 10x 41x 110x")

#Give the bet condition` 
def force(message):
    while True:
        try:
            number = float(input(message))
            if number <= 0 or number > money:
                print("That amount is not valid")
            else:
                return number
                
        except ValueError:
            print("Please enter a number and it should be positive and valid!")
            


while True:
    board()
    bet=force("How much money do you want to bet?")
    money-=bet
    print("Now you have ${} left in your pocket".format(money))
    x = input("Enter y to drop, enter n to stop")
    if x == "n":
        print("Thank you for playing our game, see you!")
        break

    elif x == "y":
        final_slot,path = drop()
        print("-------------------------------------")
        set current_column = starting_middle_position
        for each row_index from 0 to 15:
            if path[row_index] is "R":
                increment current_column
    
        # Now draw the board for this specific frame
            for i from 0 to 17:
                for j from 0 to i:
                    if i == row_index AND j == current_column:
                        print(" O ")
                    else:
                        print(" . ")
            
        print("path:"," ".join(path))
        amount = bet*final_slot
        money += amount
        money = round(money, 2)
        
        
        print("""
---------------------------------------
Your ball hit slot {},you now have ${}
---------------------------------------""".format(final_slot,money))
    else:
        print("Please input y or n")
