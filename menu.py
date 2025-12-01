#We are going to create a menu for existing python operations for vectors and matrices

#Perfect! NumPy is now successfully installed and working. Version 2.3.5 is installed. 
#The issue was that your virtual environment was pointing to the MSYS64 Python which had SSL 
#certificate problems. By switching to the native Windows Python  
import numpy as np

"""We want to create a menu for existing python operations for vectors and matrices

As the program starts, the user is presented with a menu of options:
1. Create a Vector
2. Create a Matrix
3. Quit

So let's create a condition where this menu keeps popping up until we select the quit option which is denoted as 'Q' or 'q'
"""

while True:
    print("Menu:")
    print("1. Create a Vector")
    print("2. Create a Matrix")
    print("Q. Quit")
    
    choice = input("Please select an option: ")
    
    if choice == '1':
        # Code to create a vector
        vec_input = input("Enter vector elements separated by commas: ")
        vec_elements = list(map(float, vec_input.split(',')))
        vector = np.array(vec_elements)
        print("Created Vector:", vector)
        
    elif choice == '2':
        # Code to create a matrix
        rows = int(input("Enter number of rows: "))
        cols = int(input("Enter number of columns: "))
        matrix_elements = []
        for i in range(rows):
            row_input = input(f"Enter elements for row {i+1} separated by commas: ")
            row_elements = list(map(float, row_input.split(',')))
            matrix_elements.append(row_elements)
        matrix = np.array(matrix_elements)
        print("Created Matrix:\n", matrix)
        
    elif choice.lower() == 'q':
        print("Exiting the program.")
        break
        
    else:
        print("Invalid option. Please try again.")


lis = [1,2,3]
vec = np.array(lis)

print(vec)
