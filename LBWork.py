import math

# Helper: Decimals to Fractions or clean format
def to_f(n):
    if abs(n - int(n)) < 0.001: return str(int(n))
    for d in range(2, 51):
        num = n * d
        if abs(num - round(num)) < 0.001:
            return str(int(round(num))) + "/" + str(d)
    return str(round(n, 3))

def menu():
    while True:
        print("\n=== ALG 2 MASTER (v.WORK) ===")
        print("1:Foc/Dir>Eq  2:Vtx/Dm>Eq")
        print("3:Eq>Feat     4:Circle Solv")
        print("5:3-Var Sys   6:Quad/Lin Sys")
        print("7:Exit")
        
        c = input("Sel:")
        
        if c == "1":
            fx, fy = float(input("FocX:")), float(input("FocY:"))
            dy = float(input("DirY:"))
            print("\n-Work-")
            h, k = fx, (fy + dy) / 2
            p = fy - k
            print("1.Vtx Midpt:(",to_f(h),",",to_f(k),")")
            print("2.p Dist:",to_f(p),"| 4p:",to_f(4*p))
            print("3.Eq:(x-",h,")^2=",to_f(4*p),"(y-",k,")")
            
        elif c == "2":
            h, k = float(input("VtxX:")), float(input("VtxY:"))
            fd = float(input("4p:"))
            print("1:Up 2:Dn 3:Rt 4:Lf")
            dr = input("Dir:")
            print("\n-Work-")
            print("1.Vtx:(",to_f(h),",",to_f(k),") | 4p:",fd)
            if dr=="1": print("2.Eq:(x-",h,")^2=",fd,"(y-",k,")")
            elif dr=="2": print("2.Eq:(x-",h,")^2=-",fd,"(y-",k,")")
            elif dr=="3": print("2.Eq:(y-",k,")^2=",fd,"(x-",h,")")
            elif dr=="4": print("2.Eq:(y-",k,")^2=-",fd,"(x-",h,")")
            
        elif c == "3":
            print("1:x^2 2:y^2")
            v = input("SqVar:")
            h, k = float(input("h(opp):")), float(input("k(opp):"))
            fp = float(input("4p val:"))
            print("\n-Work-")
            p = fp / 4
            print("1.Vtx:(",to_f(h),",",to_f(k),")")
            print("2.p value:",to_f(p))
            if v == "1":
                print("3.Foc:(",h,",",k,"+",to_f(p),")")
                print("4.Dir:y=",k,"-",to_f(p))
                print("\nFoc:(",to_f(h),",",to_f(k+p),")\nDir:y=",to_f(k-p))
            else:
                print("3.Foc:(",h,"+",to_f(p),",",k,")")
                print("4.Dir:x=",h,"-",to_f(p))
                print("\nFoc:(",to_f(h+p),",",to_f(k),")\nDir:x=",to_f(h-p))
            
        elif c == "4":
            d, e, f = float(input("D:")), float(input("E:")), float(input("F:"))
            print("\n-Work-")
            h, k = -d/2, -e/2
            r2 = -f + h**2 + k**2
            print("1.Ctr(-D/2, -E/2):(",to_f(h),",",to_f(k),")")
            print("2.r^2 = -F + h^2 + k^2 =",to_f(r2))
            if r2 < 0: print("No real circle")
            else: print("3.Rad:",to_f(math.sqrt(r2)),"\n4.Eq:(x-",h,")^2+(y-",k,")^2=",to_f(r2))
                
        elif c == "5":
            m = []
            for i in range(3):
                print("Eq",i+1,"(aX+bY+cZ=d)")
                m.append([float(input("a:")),float(input("b:")),float(input("c:")),float(input("d:"))])
            print("\n-Work-")
            print("1.Matrix RREF reducing...")
            for i in range(3):
                piv = m[i][i]
                if piv != 0:
                    for j in range(4): m[i][j] /= piv
                    for kr in range(3):
                        if kr != i:
                            fac = m[kr][i]
                            for j in range(4): m[kr][j] -= fac * m[i][j]
            print("2.Final X:",to_f(m[0][3]),"|Y:",to_f(m[1][3]),"|Z:",to_f(m[2][3]))

        elif c == "6":
            print("1:Parab/Lin 2:Circ/Lin")
            t = input("Sel:")
            if t == "1":
                a,b,c1 = float(input("a:")),float(input("b:")),float(input("c:"))
                m1,k1 = float(input("m:")),float(input("k:"))
                A, B, C = a, b-m1, c1-k1
                dis = B**2 - 4*A*C
                print("\n-Work-")
                print("1.Set Eq: ",a,"x^2 +",B,"x +",C,"= 0")
                print("2.Discr(B^2-4AC):",to_f(dis))
                if dis < 0: print("3.No Sol")
                else:
                    x1, x2 = (-B+math.sqrt(dis))/(2*A), (-B-math.sqrt(dis))/(2*A)
                    print("3.Roots X:",to_f(x1),"&",to_f(x2))
                    print("4.Sol1:(",to_f(x1),",",to_f(m1*x1+k1),")")
                    print("5.Sol2:(",to_f(x2),",",to_f(m1*x2+k1),")")
            else:
                h,k,r2 = float(input("h(opp):")),float(input("k(opp):")),float(input("r2:"))
                a,c1 = float(input("a(w/ y):")),float(input("c(lone):"))
                A, B, C = a**2+1, 2*a*(c1-h)-2*k, (c1-h)**2+k**2-r2
                dis = B**2 - 4*A*C
                print("\n-Work-")
                print("1.Sub x: (ay+c-h)^2+(y-k)^2=",r2)
                print("2.Quad:",A,"y^2 +",B,"y +",C,"= 0")
                print("3.Discr:",to_f(dis))
                if dis < 0: print("4.No Sol")
                else:
                    y1, y2 = (-B+math.sqrt(dis))/(2*A), (-B-math.sqrt(dis))/(2*A)
                    print("4.Sol1:(",to_f(a*y1+c1),",",to_f(y1),")")
                    print("5.Sol2:(",to_f(a*y2+c1),",",to_f(y2),")")

        elif c == "7": break
        input("\nENTER to cont...")

menu()