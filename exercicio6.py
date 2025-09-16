idade = int (input("Qual é a sua idade?"))
estudante = (input("Você é estudante?"))
if idade <= 6 or estudante == "sim":
    print ("passe livre")
elif idade >= 60:
    print ("passe livre ")
else:
    print ("precisa pagar")