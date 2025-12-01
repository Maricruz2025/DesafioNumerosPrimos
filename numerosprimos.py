def es_primo(n):
    if n < 2:
        return False
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return False
    return True

# Generar lista de primos entre 1 y 250
primos = [num for num in range(1, 251) if es_primo(num)]

# Mostrar en pantalla como tabla (15 columnas)
print("Números primos entre 1 y 250 (tabla de 15 columnas):")
for i in range(0, len(primos), 15):
    fila = primos[i:i+15]
    print("".join(f"{n:<5}" for n in fila))  # cada número ocupa 5 espacios

# Guardar en archivo results.txt
with open("results.txt", "w") as f:
    f.write("Números primos entre 1 y 250 (tabla de 15 columnas):\n")
    for i in range(0, len(primos), 15):
        fila = primos[i:i+15]
        f.write("".join(f"{n:<5}" for n in fila) + "\n")

print("✅ Resultados guardados en results.txt")


