def soma(x,y):
    return x+y
def multiplicar(x,y):
    return x*y
print('='*50)


n1 = int(input('digite um numero: '))
n2 = int(input('Digite outro numero: '))
soma_usuario= soma(n1,n2)
mult_usuario= multiplicar(n1,n2)
print('='*50)
print(f'A soma dos numeros é de:\n {n1+n2:.1f}')
print(f'A multiplicação dos numeros é de:\n {mult_usuario:.1f}')

print('='*50)
