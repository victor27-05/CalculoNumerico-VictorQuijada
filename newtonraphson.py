# ==============================
# METODO DE NEWTON - RAPHSON
# ==============================

def f(x):
    return x**3 - x - 2


def df(x):
    return 3*x**2 - 1


def newtonraphson():
    x0 = 1.5
    Es = 0.01
    NI = 100

    Ea = 100.0
    I = 1
    xi = x0

    print("-----------------------------------------------------------")
    print(" i\t   xi\t\t   xi+1\t\t   Error(%)")
    print("-----------------------------------------------------------")

    while I <= NI and Ea > Es:
        xi1 = xi - (f(xi) / df(xi))

        if I > 1:
            Ea = abs((xi1 - xi) / xi1) * 100

        print(f"{I}\t {xi:.6f}\t {xi1:.6f}\t {Ea:.6f}")

        xi = xi1
        I = I + 1

    print("\nRESULTADOS FINALES")
    print("-------------------")
    print("Raíz aproximada:", xi)
    print("Error relativo final (%):", Ea)
    print("Iteraciones:", I - 1)


# ==============================
# EJECUCION DIRECTA
# ==============================

newtonraphson()
