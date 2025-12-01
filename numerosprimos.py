def es_primo(n):
    if n < 2:
        return False
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return False
    return True

# Generar lista de primos entre 1 y 250
primos = [num for num in range(1, 251) if es_primo(num)]

# Mostrar en pantalla
print("Números primos entre 1 y 250:")
print(primos)

# Guardar en archivo results.txt
with open("results.txt", "w") as f:
    f.write("Números primos entre 1 y 250:\n")
    f.write(", ".join(map(str, primos)))

print("✅ Resultados guardados en results.txt")
