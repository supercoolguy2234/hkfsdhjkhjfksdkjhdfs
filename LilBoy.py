import math

# Helper to convert long decimals to fractions
def to_f(n):
    if abs(n - int(n)) < 0.001: return str(int(n))
    for d in range(2, 51):
        num = n * d
        if abs(num - round(num)) < 0.001:
            return str(int(round(num))) + "/" + str(d)
    return str(round(n, 3))

def menu():
    while True:
        print("\n=== ALG 2 MASTER ===")
        print("1:Foc/Dir > Eq")
        print("2:Vtx/Dm/Dir > Eq")
        print("3:Eq > Features")
        print("4:Circle (Gen>Std)")
        print("5:3-Var System")
        print("6:Quad/Lin System")
        print("7:Exit")
        
        c = input("Sel:")
        
        if c == "1":
            fx, fy = float(input("FocX:")), float(input("FocY:"))
            dy = float(input("DirY:"))
            h, k = fx, (fy + dy) / 2
            p = fy - k
            print("Vtx:(",to_f(h),",",to_f(k),")")
            print("Eq:(x-",h,")^2=",to_f(4*p),"(y-",k,")")
            
        elif c == "2":
            h, k = float(input("VtxX:")), float(input("VtxY:"))
            fd = float(input("Focal Diam(4p):"))
            print("1:Up 2:Down 3:Rgt 4:Lft")
            dr = input("Open Dir:")
            if dr=="1": print("(x-",h,")^2=",fd,"(y-",k,")")
            elif dr=="2": print("(x-",h,")^2=-",fd,"(y-",k,")")
            elif dr=="3": print("(y-",k,")^2=",fd,"(x-",h,")")
            elif dr=="4": print("(y-",k,")^2=-",fd,"(x-",h,")")
            
        elif c == "3":
            print("1:(x-h)^2 2:(y-k)^2")
            v = input("SqVar:")
            h, k = float(input("h(opp):")), float(input("k(opp):"))
            fp = float(input("4p val:"))
            p = fp / 4
            print("Vtx:(",to_f(h),",",to_f(k),")")
            if v == "1":
                print("Dir:","UP" if p>0 else "DN")
                print("Foc:(",to_f(h),",",to_f(k+p),")\nDir:y=",to_f(k-p),"|Ax:x=",to_f(h))
            else:
                print("Dir:","RGT" if p>0 else "LFT")
                print("Foc:(",to_f(h+p),",",to_f(k),")\nDir:x=",to_f(h-p),"|Ax:y=",to_f(k))
            
        elif c == "4":
            d, e, f = float(input("D(w/ x):")), float(input("E(w/ y):")), float(input("F(num):"))
            h, k = -d/2, -e/2
            r2 = -f + h**2 + k**2
            if r2 < 0: print("No real circle")
            else: print("Ctr:(",to_f(h),",",to_f(k),")\nRad:",to_f(math.sqrt(r2)),"\nEqR2:",to_f(r2))
                
        elif c == "5":
            m = []
            for i in range(3):
                print("Eq",i+1,"(aX+bY+cZ=d)")
                m.append([float(input("a:")),float(input("b:")),float(input("c:")),float(input("d:"))])
            for i in range(3):
                piv = m[i][i]
                if piv != 0:
                    for j in range(4): m[i][j] /= piv
                    for kr in range(3):
                        if kr != i:
                            fac = m[kr][i]
                            for j in range(4): m[kr][j] -= fac * m[i][j]
            print("X:",to_f(m[0][3]),"Y:",to_f(m[1][3]),"Z:",to_f(m[2][3]))

        elif c == "6":
            print("1:Parab/Lin 2:Circ/Lin")
            t = input("Sel:")
            if t == "1":
                print("y=ax^2+bx+c & y=mx+k")
                a,b,c1 = float(input("a:")),float(input("b:")),float(input("c:"))
                m1,k1 = float(input("m:")),float(input("k:"))
                A, B, C = a, b-m1, c1-k1
                dis = B**2 - 4*A*C
                if dis < 0: print("No Sol")
                else:
                    for s in [1, -1]:
                        x = (-B + s*math.sqrt(dis))/(2*A)
                        y = m1*x + k1
                        print("Pt:(",to_f(x),",",to_f(y),")")
            else:
                print("(x-h)^2+(y-k)^2=r2 & x=ay+c")
                h, k, r2 = float(input("h(opp):")), float(input("k(opp):")), float(input("r2:"))
                a, c1 = float(input("a(w/ y):")), float(input("c(lone):"))
                # Substitute x = ay + c into (x-h)^2 + (y-k)^2 = r2
                # Leads to: (ay + (c-h))^2 + (y-k)^2 - r2 = 0
                # Expansion: (a^2+1)y^2 + (2a(c-h)-2k)y + ((c-h)^2+k^2-r2) = 0
                A = a**2 + 1
                B = 2*a*(c1-h) - 2*k
                C = (c1-h)**2 + k**2 - r2
                dis = B**2 - 4*A*C
                if dis < 0: print("No Sol")
                else:
                    for s in [1, -1]:
                        y = (-B + s*math.sqrt(dis))/(2*A)
                        x = a*y + c1
                        print("Pt:(",to_f(x),",",to_f(y),")")

        elif c == "7": break
        input("\nENTER to return to menu...")

menu()