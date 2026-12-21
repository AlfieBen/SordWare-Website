from math import degrees, sin
import matplotlib.pyplot as plt

xcor = [] ; ycor = []

rang = 500
res = 10
shift = 0
pshif = 0

for z in range(rang):
    q = z / res
    xcor.append(q)
    ycor.append(sin(q % 2) * sin(q % 5))

plt.plot(xcor, ycor)
plt.show()