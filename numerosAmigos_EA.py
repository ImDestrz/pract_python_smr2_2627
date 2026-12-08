
def suma_divisores(limite):
    sumas = [0] * (limite + 1)

    # Calculamos la suma de los divisores propios de cada número
    for divisor in range(1, limite // 2 + 1):
        for multiplo in range(divisor * 2, limite + 1, divisor):
            sumas[multiplo] += divisor

    return sumas


def amigos(a, b, sumas):
    if sumas[a] == b and sumas[b] == a:
        return True
    else:
        return False


limite = 1000000

# Calculamos las sumas de los divisores
sumas = suma_divisores(limite)

# Buscamos las parejas de números amigos
parejas_amigos = []

for num_a in range(2, limite + 1):
    num_b = sumas[num_a]

    if num_b > num_a and num_b <= limite:
        if amigos(num_a, num_b, sumas):
            parejas_amigos.append((num_a, num_b))

print("Parejas de números amigos entre 1 y 1000000:")
print(parejas_amigos)
