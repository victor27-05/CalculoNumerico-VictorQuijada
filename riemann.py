# ==============================
# INTEGRACION NUMERICA
# SUMA DE RIEMANN 
# ==============================

def f(x):
    return x**2 + 1


def F(x):
    # Integral exacta de f(x) = x^2 + 1
    # ∫(x^2 + 1) dx = x^3/3 + x
    return (x**3)/3 + x


def riemann():
    a = 0          # Límite inferior
    b = 2          # Límite superior
    n = 100        # Número de subintervalos

    h = (b - a) / n
    suma = 0.0

    i = 0
    while i < n:
        x = a + i * h
        suma = suma + f(x)
        i = i + 1

    valor_aproximado = h * suma

    # Valor real usando la integral exacta
    valor_real = F(b) - F(a)

    # Error relativo porcentual
    error_relativo = abs((valor_real - valor_aproximado) / valor_real) * 100

    print("RESULTADOS")
    print("-----------")
    print("Valor aproximado:", valor_aproximado)
    print("Valor real:", valor_real)
    print("Error relativo (%):", error_relativo)


# EJECUCION DIRECTA
riemann()
