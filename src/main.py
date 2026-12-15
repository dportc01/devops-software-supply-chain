import numpy as np
import pandas as pd
from tabulate import tabulate


def matrix_multiplication():

    # Generate two random 3x3 matrices
    A = np.random.randint(1, 10, (3, 3))
    B = np.random.randint(1, 10, (3, 3))

    # Perform matrix multiplication
    C = np.matmul(A, B)

    # Convert matrices into Pandas DataFrames
    matrix_A = pd.DataFrame(A)
    matrix_B = pd.DataFrame(B)
    result = pd.DataFrame(C)

    # Write results to a text file
    with open("matrix_results.txt", "w") as file:

        file.write("MATRIX MULTIPLICATION\n\n")

        file.write("Matrix A:\n")
        file.write(tabulate(matrix_A.values.tolist(), tablefmt="grid"))
        file.write("\n\n")

        file.write("Matrix B:\n")
        file.write(tabulate(matrix_B.values.tolist(), tablefmt="grid"))
        file.write("\n\n")

        file.write("Result (A x B):\n")
        file.write(tabulate(result.values.tolist(), tablefmt="grid"))

    print("Matrix multiplication completed!")
    print("Results saved to matrix_results.txt")


matrix_multiplication()
