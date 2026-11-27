#CONVERSOSR DE METROS

metro = int(input('Digite o valor do metro: '))

def conversor(metro):
    metro_mil = metro *100
    metro_cent = metro * 10
    metro_km = metro/100
    return metro_mil, metro_cent, metro_km

print(f'o valor em milimetros , centimetros e km é de {conversor(metro)}')