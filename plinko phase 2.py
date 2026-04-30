import random
import time # for delays

def add_user_detail(player_info):
    """adding and updating dictionary value"""
    name = input("Enter your name: ").capitalize()
    location = input("Enter your location(city/country): ").capitalize()
    player_info['name']=name
    player_info['location']=location
    return  player_info

def drop():
    slot_position = 0
    path = []
    positions = [0]#match my starting position, I started my code at far left
   
    for row in range(16):
        step = random.randint(0,1)
         #if the random number return a 1 back, we go "right"
        if step == 1:
            slot_position += 1
            path.append("R")
        else:
            path.append("L")
        positions.append(slot_position)
#To see which number it goes in at last
    return slots_list[slot_position], path, positions
    
# showcase the model and the slot of the plinko
# equals to none means the function can be used with or without animation data
# position is an optional parameter, if no need to pass anything, it defaults to None
def board(positions = None):
    rows = 18
    
    for i in range(2,rows):
        print("  "*(rows-i), end = " ")# determine the spaces
       
        for j in range(i+1):
            if positions and i-2 < len(positions) and j == positions[i-2]:##Where should the ball be on this row?
                print(" O ", end=" ")
            else:
                print(" . ", end=" ")
           
        print()
    print("   110x 41x 10x  5x  3x 1.5x 1x 0.5x 0.3x 0.5x 1x 1.5x 3x 5x 10x 41x 110x")

#Give the betting input validation
def force(message, current_money):
    while True:
        try:
            number = float(input(message))
            if number <= 0 or number > current_money:
                print("That amount is not valid")
            else:
                return number
               
        except ValueError:
            print("Please enter a number and it should be positive and valid!")
           

#Main game loop
def main():
    """
    Main routine
    contains dictionary and menu
    """
    player_info= {"name":"","location":"","hight_score":,"lifetime_losses":}
    add_user_detail(player_info)
    
main()

money = float(input("How much money you want to start with?"))

slots_list = [110,41,10,5,3,1.5,1,0.5,0.3,0.5,1,1.5,3,5,10,41,110]
print("-------ಠ益ಠ-------: Plinko Board :-------ಠ益ಠ--------\n")
while True:
    if money <= 0:
        print("You are out of money! Game over.")
        break
       
    board()

    print(f"\nYou currently have ${money:.2f}")
       
    bet=force("How much money do you want to bet?",money)
       
    x = input("Enter y to drop, enter n to stop").lower()
       
    if x == "n":
        print("Thank you for playing our game, see you!")
        break

    elif x == "y":
        money -= bet
        final_slot,path, positions = drop()
    #Animation
        for i in range(len(positions)):
            print("\n" * 5) #print 5 empt lines to clear the view
            board(positions[:i+1])#Show everything from the beginning of the list up until the current step
            time.sleep(0.3) 


        amount = bet*final_slot
        money += amount
        money = round(money, 2)
           
        print("\n-------------------------------------")          
        print("path:"," ".join(path))

        if amount > bet:
            print("Nice! You won money!")
        elif amount < bet:
            print("Whoops, you lost that round!")
        else:
            print("Make steady progress!")
        print(f"Your ball hit slot {final_slot}, you now have ${money:.2f}")##
        print("-------------------------------------\n")
    else:
        print("Please input y or n")

