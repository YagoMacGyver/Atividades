#Objetivo: Criar uma calculadora que faças a principais operações matemáticas.
#O usuário deverá digitar dois números e escolher entre as operações adição, subtração, divisão e multiplicação.
#O resultado deverá ser impresso na tela
#A calculadora poderar executar as operações até que o unuário não queira mais.

"""||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||"""

borda = "|-|"*10
delimit = "_"*100
#funções para executarmos as operações
def ad (a,b):
    return a + b
def sub (a,b):
    return a - b
def div (a,b):
    if b != 0:
        return a / b
    else:
        print("Erro, divisão por 0")
def mult (a,b):
    return a * b

"""INTERFACE"""

print(f"{borda}CALCULADORA{borda}\n")

while True:
    print("| Somar       -> +       |")
    print("| Subtrair    -> -       |")
    print("| Divisão     -> /       |")
    print("| Multiplicar -> *       |")
    print("| Finalizar   -> Sair    |\n")
    operacao = input("Digita a operação: \n")

    if operacao == "SAIR" or operacao == "Sair" or operacao == "sair":
        print("Programa finalzado...")
        break

    n1 = float(input("Número 1: "))
    n2 = float(input("Número 2: "))

    if operacao == "+":
        print(f"Resultado: {n1} + {n2} = {ad(n1,n2)}")
        print('\n') 
        print('\n')
        print(delimit)
    elif operacao == "-":
        print(f"Resultado: {n1} - {n2} = {sub(n1,n2)}")
        print('\n')
        print('\n')
        print(delimit)
    elif operacao == "/":
        print(f"Resultado: {n1} / {n2} = {div(n1,n2)}")
        print('\n')
        print('\n')
        print(delimit)
    elif operacao == "*":
        print(f"Resultado: {n1} * {n2} = {mult(n1,n2)}")
        print('\n')
        print('\n')
        print(delimit)
    else:
        print("Operação inválida") 
        print('\n')
        print('\n')
        print(delimit)
