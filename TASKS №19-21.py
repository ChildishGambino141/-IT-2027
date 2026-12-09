#m=1(1 й ход Пети в игре)
#m=2(1 й ход Вани в игре)
#m=3(2 й ход Пети в игре)
#m=4(2 й ход Пети в игре)

#ДЛЯ 1 КУЧИ
'''def f(s,m):
    if s>=301: return m%2==0 #улсовие для победы(36<=s<=60)
    if s >60:return m%2==0 #условие для проигрыша
    if m ==0:return 0 #условие для проигрыша
    g=[f(s+3,m-1),f(s*5,m-1)]
    return any(g) if (m-1)%2==0 else all(g)
print("19",[s for s in range(1,301) if not f(s,1) and f(s,2)])
print("20",[s for s in range(1,301) if not f(s,1) and f(s,3)])
print("21",[s for s in range(1,301) if not f(s,2) and f(s,4)])'''


'''задача на 1 кучу'''
def f(s,m):
    if s>=51: return m%2==0#улсовие для победы(36<=s<=60)
    if m ==0:return 0#условие для проигрыша
    g=[f(s+1,m-1),f(s+4,m-1),f(s*2,m-1)]
    return any(g) if (m-1)%2==0 else all(g)
print("19",[s for s in range(1,51) if f(s,2)])
print("20",[s for s in range(1,51) if not f(s,1) and f(s,3)])
print("21",[s for s in range(1,51) if not f(s,2) and f(s,4)])

'''задача на 2 кучи'''
def f(a,b,m):
    if a*b>=63: return m%2==0
    if m ==0:return 0#
    g=[f(a+1,b,m-1),f(a,b+1, m-1),f(a*2,b,m-1),f(a,b*2,m-1)]
    return any(g) if (m-1)%2==0 else all(g)
print("19",[s for s in range(1,32) if f(2,s,2)])
print("20",[s for s in range(1,32) if not f(2,s,1) and f(2,s,3)])
print("21",[s for s in range(1,32) if not f(2,s,2) and f(2,s,4)])

'''задача на 2 кучи/неудачный ход в 19'''
from math import ceil
def f(a,b,m):
    if a+b<=108: return m%2==0
    if m ==0:return 0#
    g=[f(a-2,b,m-1),f(a,b-2, m-1),f(ceil(a/2),b,m-1),f(a,ceil(b/2),m-1)]
    return any(g) if (m-1)%2==0 else any(g) #для 19(неудачный ход)
    # return any(g) if (m-1)%2==0 else all(g) для 20-21
print("19",[s for s in range(49,200) if f(60,s,2)])
#print("20",[s for s in range(49,200) if not f(60,s,1) and f(60,s,3)])
#print("21",[s for s in range(49,200) if not f(60,s,2) and f(60,s,4)])