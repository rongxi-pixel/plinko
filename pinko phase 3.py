

"""Plinko Simulator."""

import random
import time

SLOTS_LIST = [
    110, 41, 10, 5, 3, 1.5, 1, 0.5, 0.3,
    0.5, 1, 1.5, 3, 5, 10, 41, 110
]
rows = 18


def drop():
    """Simulate dropping a Plinko ball."""

    slot_position = 0
    path = []

    # Match starting position from far left
    positions = [0]

    for _ in range(2, rows):
        step = random.randint(0, 1)

        #  The path of the ball
        if step == 1:
            slot_position += 1
            path.append("R")
        else:
            path.append("L")

        positions.append(slot_position)

    return SLOTS_LIST[slot_position], path, positions


def board(positions=None):
    """Display the Plinko board."""

    #  Draw out the basic board scheme
    for row in range(2, rows):

        # Determine spacing
        print("  " * (rows - row), end=" ")

        for col in range(row + 1):

            # Show ball position
            if (
                positions
                and row - 2 < len(positions)
                and col == positions[row - 2]
            ):
                print(" ● ", end=" ")
            else:
                print(" . ", end=" ")

        print()

    print(
        "   110x 41x 10x  5x  3x 1.5x 1x "
        "0.5x 0.3x 0.5x 1x 1.5x 3x 5x 10x 41x 110x"
    )


def check_marketing_status(player_info):
    """Check if the player should receive VIP marketing."""
    #  If the user loses more than 500,promote to VIP
    if player_info["lifetime_losses"] > 500
        and player_info["target_ads"]==False:
           
        print("VIP OFFER: Double your next deposit!")
        print("Buy more credits now!")
        player_info["target_ads"] = True
       
    # If the user didn't meet 500, then encourage them
    elif not player_info["target_ads"]:
        print("Keep playing to climb the leaderboard!")


def validate_bet(message, current_money):
    """Validate betting input."""

    while True:
        try:
            number = float(input(message))

            if number <= 0 or number > current_money:
                print("That amount is not valid.")
            else:
                return number

        except ValueError:
            print(
                "Please enter a positive valid number."
            )


def money_input(message):
    """Validate initial money input."""

    while True:
        try:
            money = float(input(message))

            if money <= 0:
                print("That amount is not valid.")
                print("Try again.")
            else:
                return money

        except ValueError:
            print(
                "Please enter a positive valid number."
            )


def print_player_summary(player_info):
    """Print player statistics."""
   
    # Showcase the user's final result
    if player_info["target_ads"]== True:
        print("-----------♔---♛-VIP-♛---♔----------")

    else:
        print("-------------------------------------")

    print(f"Name: {player_info['name']}")
    print(f"Location: {player_info['location']}")
    print(
        f"Final High Score: "
        f"${player_info['high_score']:.2f}"
    )
    print(
        f"Total Lost: "
        f"${player_info['lifetime_losses']:.2f}"
    )
    print("-------------------------------------\n")


def main():
    """Run the main Plinko game loop."""
   
    # To get user's details
    user_name = input("Enter your username: ").capitalize()

    user_location = input(
        "Enter your location (city/country): "
    ).capitalize()

    # Store player info
    player_info = {
        "name": user_name,
        "location": user_location,
        "high_score": 0,
        "lifetime_losses": 0,
        "target_ads": False,
    }

    # Ask for initial money
    money = money_input(
        "How much money do you want to start with? "
    )
    # Seperate the board with the content above
    print(
        "-------ಠ益ಠ-------: Plinko Board "
        ":-------ಠ益ಠ--------\n"
    )
    # Main loop of the game
    while True:

        if money <= 0:
            print("You are out of money! Game over.")
            break

        board()

        print(f"\nYou currently have ${money:.2f}")

        decision = input(
            "Enter y to drop, enter n to stop: "
        ).lower()
        # Let the user to choose wether they want to kill the game or not
        if decision == "n":

            print_player_summary(player_info)

            print(
                "Thank you for playing our game, see you!"
            )
            break
        # If the user enter y, then the game continues to run
        elif decision == "y":

            bet = validate_bet(
                "How much money do you want to bet? ",
                money,
            )
           
            # Calculate the winings and losings
            money -= bet

            final_slot, path, positions = drop()

            amount = bet * final_slot

            money += amount
            money = round(money, 2)

            # Animation
            for index in range(len(positions)):

                print("\n" * 5)

                board(positions[: index + 1])

                time.sleep(0.3)

            print("\n-------------------------------------")

            print("Path:", " ".join(path))

            # To indicate the user wether they lose or win money
            if amount > bet:
                print("Nice! You won money!")

            elif amount < bet:
                print("Whoops, you lost that round!")

            else:
                print("Make steady progress!")

            print(
                f"Your ball hit slot {final_slot}, "
                f"you now have ${money:.2f}"
            )

            # Calculate losses
            if amount < bet:

                loss = bet - amount

                player_info["lifetime_losses"] += loss


            # Update high score for user
            if money > player_info["high_score"]:
                player_info["high_score"] = money

            print_player_summary(player_info)

        else:
            print("Please input y or n.")

        check_marketing_status(player_info)


if __name__ == "__main__":
    main()

