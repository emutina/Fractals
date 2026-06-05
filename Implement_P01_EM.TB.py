import matplotlib.pyplot as plt
import numpy as np
'''
Liz Mutina
Tyler Beaulieu
CS5002
Project1: Programming Implementation
'''

def tree_menu(menu):
    print("**********************************")
    print("Welcome to the fractal tree plotting program, please select an option from the menu")
    print("Menu:")

    for key, value in menu.items():
        print(f"{key}: {value}")

    selection = input("What would you like to do?: ").upper()

    if selection == "E" or "P":
        return selection
    print(menu)
 

def tree(ax, x, y, length, angle, depth):
    if depth == 0:
        return

    x_end = x + length * np.cos(angle)
    y_end = y + length * np.sin(angle)
    ax.plot([x, x_end], [y, y_end], color='brown')

    next_length = length * 0.7
    next_depth = depth - 1
    tree(ax, x_end, y_end, next_length, angle - np.pi/6, next_depth)
    tree(ax, x_end, y_end, next_length, angle + np.pi/6, next_depth)

    

def main():
    menu = {
        "E": "See a basic example",
        "P": "Enter tree parameters",
        "X" : "Exit"}


    selection = tree_menu(menu) 

    if selection == "E":
        fig, ax = plt.subplots()
        plt.xlim(-50, 50)
        plt.ylim(-10, 110)
        tree(ax, 0, 0, 40, np.pi/2, 5)
        plt.show()

        selection = tree_menu(menu)

    elif selection == "P":
        branch_length = float(input("Enter branch length: "))
        branch_radius = float(input("Enter branch radius: "))
        num_branch_points = int(input("Enter number of branch points: "))
        

        # Plot the tree using the provided parameters
        fig, ax = plt.subplots()
        plt.xlim(-50, 50)
        plt.ylim(-10, 110)
        # Call a function to plot the tree with custom parameters
        tree(ax, 0, 0, branch_length, np.pi/2, num_branch_points)
        plt.show()
        selection = tree_menu(menu)
        

    elif selection == "x":
        print("Okay, sad to see you leaf!")
        return

    elif selection.isalpha != True:

        print("Invalid entry enter E or P")
        selection = tree_menu(menu)
     # pass

if __name__ == "__main__":
    main()
