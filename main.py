"""
VILLEGAS VELAZQUEZ KEVIN FERNANDO 6IV6

Es de acalarar que los sistemas utilizados en este documento (sistema de frames)
es un sistema, que hice para mi proyecto de 4to que fue hecho en custom tkinter. 
Por lo que este documento es de solo interfaz, las consultas estan en otro documento
que se referencia en este, osea consultas.py y se traen para este.

A y la mayoria de variables estan en ingles por comodidad
"""
#Importamos el modulo, de custom tkinter Y CTKMESSAGEBOX QUE SE DEBE INSTALAR TMBN
from CTkMessagebox import CTkMessagebox
import customtkinter as ctk

#ahora las cosas necesarias para importar las graficas ()
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import matplotlib.pyplot as plt

#A y tambien importanmos esto de las consultas
import consultas as cons
import Lib.comprobaciones as comp

#Ponemos el tema por default del sistema (oscuro o claro)
ctk.set_appearance_mode("dark")        

# SPonemos el color de los widgets
# Algunos temas: green, dark-blue, blue
ctk.set_default_color_theme("green")    

#Creamos la clase App
class App(ctk.CTk):
    #La parte inicial se hace en el init de la clase
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        #Ponemos el titulo correspondiente
        self.title("App")    
        #Las dimensiones de la ventana
        self.geometry("1280x720")
        self.current_frame = None
        self.show_frame(MainFrame)

    #Aca cambiamos de ventana, mi mayor orgullo y sistema chistoso de ventanas para custom tkinter >:3
    def show_frame(self, frame_class, *args, **kwargs):
        #Aca verifica si existe y toma la funcion y la elimina
        if self.current_frame is not None:
            self.current_frame.destroy()

        #Creamos la nueva frame
        self.current_frame = frame_class(self, *args, **kwargs)
        self.current_frame.pack(fill="both", expand=True)

class MainFrame(ctk.CTkFrame):
    def __init__(self, master):
        super().__init__(master)
        #Creamos un label de bienvenida
        self.label = ctk.CTkLabel(self, text="Sistema para graficar linea recta", font=ctk.CTkFont(size=20, weight="bold"))
        self.label.pack(pady=20)
        
        self.pend_entry = ctk.CTkEntry(self, placeholder_text="Pendiente (m)")
        self.pend_entry.pack(pady=10)

        self.int_entry = ctk.CTkEntry(self, placeholder_text="Interseccion (b)")
        self.int_entry.pack(pady=10)

        #Creamos un boton para mostrar la grafica
        self.button = ctk.CTkButton(self, text="Mostrar grafica", command=self.verify_data)
        self.button.pack(pady=10)
    
    def verify_data(self):
        #Aqui se haran algunas comprobaciones para veriifciar si se podra graficar o no
        m = self.pend_entry.get()
        b = self.int_entry.get()
        if (m == '' or b == ''):
            CTkMessagebox(title="Error", message="Por favor ingrese valores para m y b.", icon="cancel")
            return

        if not comp.es_numero([m, b]):
            CTkMessagebox(title="Error", message="Por favor ingrese valores numéricos para m y b.", icon="cancel")
            return

        if (m == '0' and b == '0'):
            CTkMessagebox(title="Error", message="Por favor ingrese por favor valores validos", icon="cancel")
            return
        #y una vez verificado se muestra la grafica en UNA VENTANA NUEVA
        self.master.show_frame(ConsultFrame, cons.do_graphic(float(m),float(b)))

class ConsultFrame(ctk.CTkFrame):
    def __init__(self, master, ref_consult, *args, **kwargs):
        super().__init__(master, *args, **kwargs)
        self.master = master
        
        #Título de la consulta
        self.title_label = ctk.CTkLabel(self, text="Consulta", font=("Arial", 20))
        self.title_label.pack(pady=20)
        
        #Ejecutar la función de consulta y obtener la figura
        fig = ref_consult  #Aqui la consulta chistosa

        #Crear un canvas para mostrar la figura
        canvas = FigureCanvasTkAgg(fig, master=self)
        canvas.draw()
        canvas.get_tk_widget().pack()
        
        self.frame_button = ctk.CTkFrame(self)
        #Botón para volver a la ventana principal
        self.back_button = ctk.CTkButton(self.frame_button, text="Volver", command=self.close)

        self.back_button.grid(row=0, column=0)
        self.frame_button.pack(pady=20)
    def close(self):
        #self.canvas.get_tk_widget().destroy()  # Destruir el widget del canvas
        #plt.close(self.fig)  # Cerrar la figura para liberar recursos POR QUE SI NO SE TRABA JAJAJA
        self.master.show_frame(MainFrame)

if __name__ == "__main__":
    app = App()
    #Corremos la app
    app.mainloop()  