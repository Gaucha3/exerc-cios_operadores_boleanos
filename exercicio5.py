login = (input("Digite seu usuário:"))
senha = int (input("Digite sua senha:"))
if login == "admin" and senha == 1234:
    print ("login autorizado!")
else:
    print ("login não autorizado")
    