# ==============================
# METODO DE BISECCION
# ==============================

def f(x):
    # Función definida( se puede cambiar)
    return x**3 - x - 2


def biseccion():
    # Valores definidos en el código
    a = 1
    b = 2
    Es = 0.01      # Error esperado (%)
    NI = 100       # Número máximo de iteraciones

    Ea = 100.0
    I = 1
    M_Actual = 0.0
    M_Previo = 0.0

    while I < NI and Ea > Es:
        M_Previo = M_Actual
        M_Actual = (a + b) / 2

        if f(M_Actual) * f(b) < 0:
            a = M_Actual
        else:
            b = M_Actual

        if I > 1:
            Ea = abs((M_Actual - M_Previo) / M_Actual) * 100

        I = I + 1

    print("RESULTADOS")
    print("-----------")
    print("Raíz aproximada (M_Actual):", M_Actual)
    print("Error aproximado (%):", Ea)
    print("Iteraciones:", I)


# ==============================
# EJECUCION DIRECTA
# ==============================

biseccion()
