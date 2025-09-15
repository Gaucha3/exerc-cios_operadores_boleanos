idade = (input ("você é maior de idade?"))
atestado = (input ("você tem atestado?"))
if idade == "sim" and atestado == "sim":
    print ("Pode se inscrever")
elif idade == "não"  or atestado == "não":
    print ("Não pode se inscrever")