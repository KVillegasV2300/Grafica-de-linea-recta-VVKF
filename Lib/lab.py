'''
ESTA PARTE ES MERAMENTE UN EXPERIMENTO AISLADO ANTES DE IMPLEMENTARLO EN LA APP FINAL

Atte: Kevin :b
'''

import numpy as np
import matplotlib.pyplot as plt

#f(x)=mx+b
x=np.linspace(-10, 10, 100)
b= 100
m= 8
y=m*x+b

plt.plot(x,y,"r--",label="recta")
plt.ylabel("y")
plt.xlabel("x")
plt.title("Recta y=mx+b")

plt.grid()
plt.axhline(0, color='black')
plt.axvline(0, color='black')
plt.show()
