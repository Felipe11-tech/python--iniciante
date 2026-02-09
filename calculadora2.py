numero1=int(input("Digite seu primeiro numero:"))
numero2=int(input("Digite seu segundo número:"))

operacao= input("Escolha sua operação (+,-,*,/):")

if operacao == "+": 
 resultado = numero1+numero2 
elif operacao == "-" :
 resultado = numero1-numero2
elif operacao == "*" :
 resultado = numero1*numero2
elif operacao == "/" :
 resultado = numero1/numero2 
print( "O resultado é:",resultado)

