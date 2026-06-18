andares_validos = [-2, -1, 0, 1, 2, 3, 4]

elevador_A = 0
elevador_B = 4

chamadas = []

def escolher_elevador(origem):
    dist_A = abs(origem - elevador_A)
    dist_B = abs(origem - elevador_B)

    if dist_A <= dist_B:
        return "A"
    else:
        return "B"


while True:
    print("\n=== SISTEMA DE ELEVADORES ===")
    print("Elevador A:", elevador_A)
    print("Elevador B:", elevador_B)

    origem = int(input("Andar atual: "))
    destino = int(input("Andar de destino: "))

    # validação
    if origem not in andares_validos or destino not in andares_validos:
        print("❌ Andar inválido!")
        continue

    # salva chamada na lista
    chamadas.append((origem, destino))

    elevador = escolher_elevador(origem)

    if elevador == "A":
        print("🚪 Elevador A foi escolhido")
        print(f"Indo de {origem} para {destino}")
        elevador_A = destino
    else:
        print("🚪 Elevador B foi escolhido")
        print(f"Indo de {origem} para {destino}")
        elevador_B = destino

    print("✅ Viagem concluída!")

    continuar = input("Deseja nova chamada? (s/n): ")

    if continuar.lower() != "s":
        print("\n🏁 Sistema encerrado")
        print("Total de chamadas:", len(chamadas))
        break