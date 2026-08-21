import threading

TIEMPO = 30

carros = {
    "Norte a Sur": 20,
    "Sur a Norte": 100,
    "Este a Oeste": 50,
    "Oeste a Este": 35
}
lock = threading.Lock()

def banquero(direccion):
    with lock:

        if carros[direccion] > 0:
            carros[direccion] -= 1
            return 1

        return 0

# HILO DE CADA DIRECCIÓN

def pasar_carro(direccion, resultado):

    resultado[direccion] = banquero(direccion)

# SIMULACIÓN

ciclo = 1

while sum(carros.values()) > 0:
    print(f"\nCICLO {ciclo}")

# NORTE - SUR

    print("\nSemáforo Norte - Sur")
    print(f"Tiempo: {TIEMPO} segundos")

    resultado = {}

    hilo1 = threading.Thread(
        target=pasar_carro,
        args=("Norte a Sur", resultado)
    )
    hilo2 = threading.Thread(
        target=pasar_carro,
        args=("Sur a Norte", resultado)
    )

    hilo1.start()
    hilo2.start()
    hilo1.join()
    hilo2.join()

    print(
        f"Norte a Sur: pasaron {resultado['Norte a Sur']} "
        f"y quedan {carros['Norte a Sur']}"
    )

    print(
        f"Sur a Norte: pasaron {resultado['Sur a Norte']} "
        f"y quedan {carros['Sur a Norte']}"
    )

#ESTE - OESTE
    
    print("\nSemáforo Este - Oeste")
    print(f"Tiempo: {TIEMPO} segundos")

    resultado = {}

    hilo3 = threading.Thread(
        target=pasar_carro,
        args=("Este a Oeste", resultado)
    )

    hilo4 = threading.Thread(
        target=pasar_carro,
        args=("Oeste a Este", resultado)
    )

    hilo3.start()
    hilo4.start()
    hilo3.join()
    hilo4.join()

    print(
        f"Este a Oeste: pasaron {resultado['Este a Oeste']} "
        f"y quedan {carros['Este a Oeste']}"
    )
    print(
        f"Oeste a Este: pasaron {resultado['Oeste a Este']} "
        f"y quedan {carros['Oeste a Este']}"
    )
    ciclo += 1

print("\nTodos los carros han pasado.")