nome = input("Qual o seu nome?")
idade=int(input("Qual a sua idade?"))
if idade<13:
 categoria="criança"
elif idade<18:
 categoria="adolescente"
else:
 categoria="adulto"
print(f"{nome}, você é considerado {categoria}.")
 