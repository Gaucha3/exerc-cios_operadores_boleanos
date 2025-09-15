estudante = (input("Você é estudante?"))
idade = int(input("qual a sua idade?"))
if estudante == "sim" or idade < 12:
    print("Paga meia entrada")
elif idade >= 60:
    print ("você é idoso, paga meia entrada")
else:
    print("Paga entrada inteira")