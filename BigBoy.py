import math

def poly_solve():
    deg = int(input("Degree (2-5): "))
    c = []
    for i in range(deg + 1):
        c.append(float(input("x^" + str(deg-i) + " coeff: ")))
    
    print("\nResults:")
    # Finding integer roots/factors
    roots = []
    for x in range(-100, 101):
        res = 0
        for i, coeff in enumerate(c[::-1]):
            res += coeff * (x**i)
        if res == 0: roots.append(x)
    
    if roots:
        print("Integer Roots:", roots)
        factored = ""
        for r in roots:
            factored += "(x" + ("-"+str(r) if r>0 else "+"+str(abs(r))) + ")"
        print("Factors Found:", factored)
    else:
        print("No integer roots. Use PolySmlt2 App for decimals.")

def menu():
    while True:
        print("\n=== ALG 2 CHEAT APP ===")
        print("1: Poly Solver/Factor")
        print("2: Quadratic Formula")
        print("3: Logs & Compound Int")
        print("4: Circle/Conic Solver")
        print("5: Systems (2x2)")
        print("6: Seq & Series")
        print("7: Exit")
        
        choice = input("Select: ")
        
        if choice == "1":
            poly_solve()
        
        elif choice == "2":
            a, b, c = float(input("a: ")), float(input("b: ")), float(input("c: "))
            d = b**2 - 4*a*c
            print("Discrim:", d)
            if d >= 0:
                print("x1:", (-b+math.sqrt(d))/(2*a))
                print("x2:", (-b-math.sqrt(d))/(2*a))
            else:
                re = -b/(2*a)
                im = math.sqrt(-d)/(2*a)
                print("Roots:", re, "+/-", im, "i")

        elif choice == "3":
            print("1: log_b(x) | 2: A=Pe^rt")
            s = input("?: ")
            if s == "1":
                b, x = float(input("Base: ")), float(input("x: "))
                print("Ans:", math.log(x, b))
            else:
                p, r, t = float(input("P: ")), float(input("r: ")), float(input("t: "))
                print("Total:", p * math.exp(r*t))

        elif choice == "4":
            print("x^2+y^2+Dx+Ey+F=0")
            D, E, F = float(input("D: ")), float(input("E: ")), float(input("F: "))
            h, k = -D/2, -E/2
            r2 = -F + h**2 + k**2
            if r2 >= 0:
                print("Center:", (h, k), "Radius:", math.sqrt(r2))
            else: print("Complex/No Circle")

        elif choice == "5":
            a1, b1, c1 = float(input("a1: ")), float(input("b1: ")), float(input("c1: "))
            a2, b2, c2 = float(input("a2: ")), float(input("b2: ")), float(input("c2: "))
            det = a1*b2 - a2*b1
            if det != 0:
                print("x:", (c1*b2-c2*b1)/det, "y:", (a1*c2-a2*c1)/det)
            else: print("No unique solution")

        elif choice == "6":
            a1, rd, n = float(input("a1: ")), float(input("d/r: ")), float(input("n: "))
            print("Arith an:", a1+(n-1)*rd)
            print("Geom an:", a1*(rd**(n-1)))

        elif choice == "7":
            break

menu()