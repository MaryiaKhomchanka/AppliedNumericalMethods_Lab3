import numpy as np


# PARABOLIC

def parabolicMethod(func, a_start, b_start, y_shift, epsilon):

    a = a_start
    b = b_start
    
    # saving root from prev step to check how much the answer changes
    x_prev = float('inf')  # inf to ensure the first check succeeeds
    
    iteration = 0
    max_iterations = 1000  # to prevent program freezing
    

    print("-" * 65)
    print(f"{'k':<5} | {'Delta':<25} | {'x_k':<25}")
    print("-" * 65)


    while iteration < max_iterations:
        iteration += 1
        
        # midpoint of the current segment
        x0 = (a + b) / 2.0
        
        # finding function in all 3 point a,b,x
        fa = func(a) + y_shift
        fx0 = func(x0) + y_shift
        fb = func(b) + y_shift 

        # interpolation
        # A*x^2 + B*x + C = 0 (here coef are a2, a1, a0)
        try:
            # takes the X and Y coordinates of 3 points & return the coeff of a parabola
            coeffs = np.polyfit([a, x0, b], [fa, fx0, fb], 2)
            a2, a1, a0 = coeffs # a2 - for the square, a1 - for x, a0 - free term
        except:
            # for error (or points are on one line)
            x_new = x0 
            a2, a1, a0 = 0, 0, 0

        discriminant = a1**2 - 4*a0*a2
        
        # check the D
        if discriminant < 0 or abs(a2) < 1e-15:
            x_new = x0 
        else:
            sqrt_d = np.sqrt(discriminant)

            x_root1 = (-a1 + sqrt_d) / (2*a2)
            x_root2 = (-a1 - sqrt_d) / (2*a2)
            
            # choosing the right root (which is inside the interval [a, b])
            in_1 = a <= x_root1 <= b
            in_2 = a <= x_root2 <= b
            
            if in_1 and not in_2:
                x_new = x_root1      # 1 in second out -> take 1
            elif in_2 and not in_1:
                x_new = x_root2      # 2 in -> take 2
            elif in_1 and in_2:
                # if both in -> take the closes to the x0
                if abs(x_root1 - x0) < abs(x_root2 - x0):
                    x_new = x_root1
                else:
                    x_new = x_root2
            else:
                # if parabola beyond interval
                x_new = x0

        delta = abs(x_new - x_prev)

        print(f"{iteration:<5} | {delta:<25.10f} | {x_new:<25.10f}")

        # if difference between the new & old root is less than ε this is the answer
        if delta < epsilon:
            print("-" * 65)
            return x_new, iteration

        x_prev = x_new
        
        # narrowing of the interval
        if x0 <= x_new <= b:
            a = x0  # move left side to the mid
        else:
            b = x0  # or right side
            
    return x_prev, iteration

def func_variant_7(x):
    # var 7: x * 2^(3x)
    return x * (2**(3 * x))

#---------------------------------------
# BISECTION

def Bisection(Function, a, b, c = 0.0, Tolerance = 1e-6, MaxIterations = 1000):

    def g(x):
        return Function(x) + c
    
    if g(a) * g(b) >= 0: 
        raise ValueError("The function must have different signs at points a and b")
    
    Iteration = 0
    PreviousMid = None

    while (b - a) / 2.0 > Tolerance and Iteration < MaxIterations:
        Iteration += 1
        MidPoint = (a + b) / 2.0

        if PreviousMid is None:
            Delta = float('inf')
        else:
            Delta = abs(MidPoint - PreviousMid)

        print("Interation:", Iteration, " Midpoint:", MidPoint, " Delta:", Delta)
        PreviousMid = MidPoint
    
        if abs(g(MidPoint)) < Tolerance:
            return MidPoint, Iteration
        
        if g(a) * g(MidPoint) < 0:
            b = MidPoint
        else:
            a = MidPoint

    return (a + b) / 2.0, Iteration


def main():
    while True:
        print("Choose the method you want to use")
        print(" ")
        print("1) Parabolic Method")
        print("2) Bisection Method")
        print("3) Exit")

        ChoiceMethod = input("Enter your choice: ")

        if ChoiceMethod == "1":
             
            print(" ")
            func_name = "x * 2^(3x) - 29"
            print(f"\nFunction: {func_name}")
            a_val = 1.0
            b_val = 4.0
            target_func = func_variant_7
            print(f"Interval : a = {a_val}, b = {b_val}")

            try:
                eps_input = input("\nEnter accuracy (ε): ").strip()
                if not eps_input:
                    epsilon = 0.0001
                else:
                    epsilon = float(eps_input)
            except ValueError:
                print("Invalid number. Using default 0.0001")
                epsilon = 0.0001

            y_shift = -29.0

            root, n_iter = parabolicMethod(target_func, a_val, b_val, y_shift, epsilon)

            print("\nRESULTS")
            print(f"Function: {func_name}")
            print(f"ε = {epsilon}")
            print(f"X = {root:.6f}")
            print(f"n = {n_iter}")



        elif ChoiceMethod == "2":
         

            while True:
                print(" ")
                print("1) f(x) = x * 2^(3x), interval [1, 4], c = -29")
                print("2) Exit")
                ChoiceBisection = input("Enter your choice: ")

                if ChoiceBisection == "1":

                    def f(x):
                        return x * 2**(3 * x)
        
                    Root, Iterations = Bisection(f, 1, 4, c = -29, Tolerance = 0.01)
                    print("Tolerance = 0.01")
                    print( "Root: ", Root)
                    print( "Iterations: ", Iterations)

                    print (" ")

                    Root, Iterations = Bisection(f, 1, 4, c = -29, Tolerance = 0.0001)
                    print("Tolerance = 0.0001")
                    print( "Root: ", Root)
                    print( "Iterations: ", Iterations)

                elif ChoiceBisection == "2":
                    break

        elif ChoiceMethod == "3":
            print("Exiting")
            break



if __name__ == "__main__":
    main()

    