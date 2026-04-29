'''
Libreria personal de comprobaciones numericas (version recortada y adaptada al programa :b)
'''

def es_numero(valores):
    longitud = len(valores)
    cantidad = 0
    #Aqui retorna si es int o float
    for v in valores:
        if isinstance(v, (int, float)):
            cantidad += 1
        
        #Si es cadena, intentamos convertirla
        if isinstance(v, str):
            try:
                float(v)  #Si se convierte sin error, es un número etnonces
                cantidad += 1
            except ValueError:
                cantidad += 0
    if cantidad == longitud:
        return True
    else:
        return False

def es_float(valores):
    longitud = len(valores)
    cantidad = 0
    for v in valores:
        if isinstance(v, float):
            cantidad += 1
        if isinstance(v, str):
            try:
                float(v)
                cantidad += 1
            except ValueError:
                cantidad += 0
    if cantidad == longitud:
        return True
    else:
        return False

def es_entero(valores):
    longitud = len(valores)
    cantidad = 0
    for v in valores:
        if isinstance(v, int):
            cantidad += 1
        if isinstance(v, str):
            try:
                int(v)
                cantidad += 1
            except ValueError:
                cantidad += 0
    if cantidad == longitud:
        return True
    else:
        return False

def esta_rango(l1, l2, valor):
    if l1 <= valor <= l2:
        return True
    else:
        return False    