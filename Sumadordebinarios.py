def AND(a, b):
    #Devuele "1" si ambos bits son "1".
    return 1 if a == 1 and b == 1 else 0

def OR(a, b):
    # Devuelve "1" si uno de de los bits tiene "1".
    return 1 if a == 1 or b == 1 else 0

def NOT(a):
    # Al entrar un "0" devuelve un "1", y visevera. 
    return 1 if a == 0 else 0


def XOR(a, b):
    # Como solo usamos AND, OR y NOT se construye el XOR con las tres operaciones anteriores.
    # Fórmula lógica: (a OR b) AND NOT(a AND b)
    return AND(OR(a, b), NOT(AND(a, b)))

def Sumador(a, b, CarryEntrada):
    # Esta función suma dos bits (a y b) más un acarreo(carry) de entrada.

    # La suma se calcula con dos XOR encadenados
    suma = XOR(XOR(a, b), CarryEntrada)

    # El acarreo de salida se calcula con varias combinaciones AND y OR
    CarrySalida = OR(
        AND(a, b),
        OR(AND(a, CarryEntrada), AND(b, CarryEntrada))
    )

    # Devuelve el bit de suma y el acarreo resultante
    return suma, CarrySalida

def VerificarBits(binario):
    # Esta función revisa que el usuario haya escrito SOLO 4 bits
    # y que solo sean 0 o 1 (binario).

    if len(binario) != 4:
        return False

    for bit in binario:
        if bit not in "01":
            return False

    return True

def ListaBinario(binario):
    # Convierte el número binario (cadena de texto) en una lista de enteros.
    # Ejemplo: "1010" -> [1, 0, 1, 0]

    return [int(bit) for bit in binario]


def InvertirBits(bits):
    # Paso 1: invertir cada bit con NOT
    invertidos = [NOT(bit) for bit in bits]

    # Paso 2: sumar 1 al resultado invertido
    uno = [0, 0, 0, 1]

    resultado, _ = SumaBinarios(invertidos, uno)

    return resultado

def SumaBinarios(A, B):
    # Inicializamos el acarreo en 0 (no hay acarreo al empezar)
    acarreo = 0

    # Creamos una lista vacía para el resultado final
    resultado = [0, 0, 0, 0]

    # Recorremos los bits de derecha a izquierda (índice 3 a 0)
    for i in range(3, -1, -1):
        resultado[i], acarreo = Sumador(A[i], B[i], acarreo)

    return resultado, acarreo


def UsuariosPasos():
    print("\n CALCULADOR DE BINARIOS ")
    print("Genera sumas y restas de bits")
    print("\nSolo puedes usar 4 bits y solo 0 o 1.")


def MostrarMenu():
    print("Elige una opción:")
    print("1) Sumar dos binarios de 4 bits")
    print("2) Restar dos binarios de 4 bits")
    print("3) Salir")


def main():
    # Mostramos instrucciones iniciales para que el usuario entienda el programa.
    UsuariosPasos()

    # Repite este menú infinitamente hasta que el usuario elija salir.
    while True:

        MostrarMenu()
        opcion = input("Opción: ")

        if opcion == "1":
            # Pedimos los dos números binarios al usuario
            A = input("Ingresa el primer binario (4 bits): ")
            B = input("Ingresa el segundo binario (4 bits): ")

            # Verificamos que ambos sean binarios válidos de 4 bits
            if not VerificarBits(A) or not VerificarBits(B):
                print("Error: debes ingresar exactamente 4 bits (solo 0 y 1).")
                continue   # Vuelve al menú.

            listaA = ListaBinario(A)
            listaB = ListaBinario(B)

            # Realizamos la suma binaria
            resultado, acarreo = SumaBinarios(listaA, listaB)

            # map(str, resultado) convierte cada número a texto
            # "".join(...) los une en una sola cadena binaria
            print("Resultado:", "".join(map(str, resultado)))
            print("Acarreo final:", acarreo)

        elif opcion == "2":
            # Pedimos los valores para la resta
            A = input("Ingresa el primer binario de 4 bits: ")
            B = input("Ingresa el segundo binario de 4 bits: ")

            if not VerificarBits(A) or not VerificarBits(B):
                print("Error: debes ingresar exactamente 4 bits.")
                continue

            listaA = ListaBinario(A)
            listaB = ListaBinario(B)

            # Convertimos B a complemento a 2
            B_comp2 = InvertirBits(listaB)

            # Restar es sumar A + complemento a 2 de B
            resultado, acarreo = SumaBinarios(listaA, B_comp2)

            print("Resultado (A - B):", "".join(map(str, resultado)))
            print("Acarreo final:", acarreo)

        elif opcion == "3":
            print("Gracias por usar el programa. ¡Hasta luego!")
            break   # Sale del while y termina el programa

        else:
            print("Opción inválida. Intenta de nuevo.")

# Ejecutar programa
main()
