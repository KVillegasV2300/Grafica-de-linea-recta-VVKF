#IMPORTAMOS LO RESPECTIVO PARA LAS GRAFICAS
import numpy as np
import matplotlib.pyplot as plt

#Considerando que la formula es y= mx+b
def do_graphic(m,b):
    x=np.linspace(-10, 10, 100)
    y=m*x+b
    fig, ax = plt.subplots()
    ax.plot(x,y,"r--")
    ax.set_ylabel("y")
    ax.set_xlabel("x")
    ax.set_title("Recta y=mx+b")

    ax.grid()
    ax.axhline(0, color='black')
    ax.axvline(0, color='black')

    plt.close(fig)  # Cierra la figura para QUE NO CRASHIE
    return fig
