alturas = []
generos = []

TOTAL_PESSOAS = 15
print(f"Por favor, insira a altura (em metros) e o gênero (M/F) de {TOTAL_PESSOAS} pessoas.")
for i in range(TOTAL_PESSOAS):
    while True:
        try:
            altura = float(input(f"Digite a altura da {i+1}ª pessoa (ex: 1.75): "))
            if altura > 0:
                break
            print("Altura inválida. Digite um número positivo.")
        except ValueError:
            print("Entrada inválida. Digite um número para a altura.")
    while True:
        genero = input(f"Digite o gênero da {i+1}ª pessoa (M/F): ").upper()
        if genero in ['M', 'F']:
            break
        print("Gênero inválido. Digite 'M' ou 'F'.")
    alturas.append(altura)
    generos.append(genero)

print("\n Resultados da Pesquisa ")
print(f"A maior altura do grupo é: {max(alturas):.2f}m")
print(f"A menor altura do grupo é: {min(alturas):.2f}m")
print(f"O número de mulheres é: {generos.count('F')}")
alturas_masculinas = [alturas[i] for i in range(TOTAL_PESSOAS) if generos[i] == 'M']
if alturas_masculinas:
    print(f"A média de altura dos homens é: {sum(alturas_masculinas)/len(alturas_masculinas):.2f}m")
else:
    print("Não foram inseridos dados de pessoas do gênero Masculino.")