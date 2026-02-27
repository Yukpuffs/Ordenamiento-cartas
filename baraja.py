
palos = ["T", "P", "D", "C"] # First black then red, T = Trebol, P = Picas, C = Corazones, D = Diamantes
valores = ["Q", "05", "03", "04", "02", "08", "07", "06", "09", "10", "K", "A", "J"]
cartas = []

def crear_baraja(palos, valores): # Function to merge the list of palos and valores to create the baraja
    for palo in palos:
        for valor in valores:
            cartas.append(f"{palo}{valor}")


def organizar_cartas(cartas): # Function to organize the cards in order, first by palo and then by valor using the insertion sort algorithm
    n = len(cartas)
    for i in range(1, n):
        key = cartas[i]
        j = i - 1
        while j >=0 and key > cartas[j]:
            cartas[j + 1] = cartas[j]
            j -= 1
        cartas[j + 1] = key    
    return cartas    



crear_baraja(palos, valores)
print(cartas) # Baraja for color 
org = organizar_cartas(cartas)
print(org)

