import numpy as np

# ======= 助教請在這裡改參數========
p       = 49.0 / 100.0
q       = 51.0 / 100.0
P_goal  = 1.0 /100.0
Q_goal  = 99.0/100.0
# ================================
P_Bob = p
Q_Eve = q

Manipulation_String = []

def Polarize(P_Bob, P_goal, Q_Eve, Q_goal):
    c = 'N'
    if (P_Bob > P_goal):
        c = 'P'
        P_Bob = P_Bob**2
        Q_Eve = Q_Eve**2
    elif (Q_Eve < Q_goal):
        c = 'S'
        P_Bob = 1 - (1-P_Bob)**2
        Q_Eve = 1 - (1-Q_Eve)**2
    
    print(f"c = {c} , p' = {P_Bob:.6f}, q' = {Q_Eve:.6f}\n")
    return P_Bob, Q_Eve, c


print(f"Original: p' = {P_Bob:.6f}, q' = {Q_Eve:.6f}\n")
while (P_Bob >= P_goal or Q_Eve <= Q_goal):
    P_Bob, Q_Eve, c = Polarize(P_Bob, P_goal, Q_Eve, Q_goal)
    Manipulation_String.append(c)

print("Iteration Finish")
result = ''.join(Manipulation_String)
print(result)

