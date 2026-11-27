#CONVERSOR DE DOLAR PARA REAL

def conversor(a):
    dolar = 5.14*a
    return dolar
def conversor0(a):
     real = a/5.14
     return real

n0 = float(input('digite um numero real: '))
print(f'No USA custa U$$ {conversor0(n0):.2f}')
n1 = float(input('Digite quantos dolares custa o jogo no USA:'))
n1_dollar = conversor(n1)
print(f'O preço no Brasil é de  R$ {n1_dollar:.2f} ')


