import math

# Memory-efficient fraction/clean number helper
def to_f(n):
    if abs(n - int(n)) < 0.001: return str(int(n))
    for d in range(2, 51):
        if abs(n*d - round(n*d)) < 0.001: return str(int(round(n*d)))+"/"+str(d)
    return str(round(n, 2))

def step(m): 
    print(m)
    input("[NEXT STEP - ENT]")

def menu():
    while True:
        print("\n--- ALG 2 MASTER ---")
        print("1:Parab 2:Circ 3:3-Var\n4:Quad/Lin Sys 5:Exit")
        c = input("Sel: ")
        if c == "5": break
        
        if c == "1":
            fx, fy = float(input("FocX: ")), float(input("FocY: "))
            dy = float(input("DirY: "))
            h, k = fx, (fy + dy) / 2
            p = fy - k
            print("\n-- WORK --")
            step("Vtx Midpoint: ("+str(fx)+", ("+str(fy)+"+"+str(dy)+")/2)")
            step("Vertex (h,k): ("+to_f(h)+", "+to_f(k)+")")
            step("p = FocY - VtxY = "+str(fy)+" - "+str(k)+" = "+to_f(p))
            print("Eq: (x-"+to_f(h)+")^2 = "+to_f(4*p)+"(y-"+to_f(k)+")")

        elif c == "2":
            d, e, f = float(input("D: ")), float(input("E: ")), float(input("F: "))
            h, k = -d/2, -e/2
            r2 = -f + h**2 + k**2
            print("\n-- WORK --")
            step("h = -D/2 = -"+str(d)+"/2 = "+to_f(h))
            step("k = -E/2 = -"+str(e)+"/2 = "+to_f(k))
            step("r^2 = -F+h^2+k^2 = "+str(-f)+"+"+str(h**2)+"+"+str(k**2))
            print("Ctr: ("+to_f(h)+","+to_f(k)+") | r^2: "+to_f(r2))

        elif c == "3":
            m = []
            for i in range(3):
                print("Eq "+str(i+1))
                m.append([float(input("a:")), float(input("b:")), float(input("c:")), float(input("d:"))])
            print("\n-- WORK (Gaussian) --")
            for i in range(3):
                piv = m[i][i]
                for j in range(4): m[i][j] /= piv
                for kr in range(3):
                    if kr != i:
                        fac = m[kr][i]
                        for j in range(4): m[kr][j] -= fac * m[i][j]
                step("Reduced Column "+str(i+1))
            print("X="+to_f(m[0][3])+" Y="+to_f(m[1][3])+" Z="+to_f(m[2][3]))

        elif c == "4":
            print("1:Parab/Lin 2:Circ/Lin")
            t = input("Sel: ")
            if t == "1":
                a, b, c1 = float(input("a:")), float(input("b:")), float(input("c:"))
                m1, k1 = float(input("m:")), float(input("k:"))
                A, B, C = a, b-m1, c1-k1
                dis = B**2 - 4*A*C
                print("\n-- WORK --")
                step(str(a)+"x^2 + "+str(B)+"x + "+str(C)+" = 0")
                if dis >= 0:
                    for s in [1, -1]:
                        x = (-B + s*math.sqrt(dis))/(2*A)
                        y = m1*x + k1
                        print("x = "+to_f(x)+" -> y = "+str(m1)+"("+to_f(x)+")+"+str(k1))
                        print("Pt: ("+to_f(x)+", "+to_f(y)+")")
            else:
                h, k, r2 = float(input("h(opp):")), float(input("k(opp):")), float(input("r2:"))
                a, c1 = float(input("a(w/ y):")), float(input("c(lone):"))
                A, B, C = a**2+1, 2*a*(c1-h)-2*k, (c1-h)**2+k**2-r2
                dis = B**2 - 4*A*C
                print("\n-- WORK --")
                step("Sub x = "+str(a)+"y + "+str(c1))
                step("Expand to: "+str(A)+"y^2 + "+str(B)+"y + "+str(C)+" = 0")
                if dis >= 0:
                    for s in [1, -1]:
                        y = (-B + s*math.sqrt(dis))/(2*A)
                        x = a*y + c1
                        print("y = "+to_f(y)+" -> x = "+str(a)+"("+to_f(y)+")+"+str(c1))
                        print("Pt: ("+to_f(x)+", "+to_f(y)+")")
        input("\n[ENT] to menu")

menu()