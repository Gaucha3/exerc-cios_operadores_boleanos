idade = int (input("digite sua idade: "))
if idade >= 18:
    codigo_de_entrada = input ("Digite o código de entrada: ")
    if codigo_de_entrada == "524":
        print ("Entrada permitida, apreoveite o evento!")
    else:
        print ("Entrada negada, tenha uma boa noite!")
elif idade < 18:
    acompanhantes =(input("Você é menor de idade, está acompanhada dos seus responsáveis? [s/n]: "))
    if acompanhantes == "s":
        responsaveis = int (input("Digite a idade dos seus responsáveis:"))
        if responsaveis >= 18:
            print ("Entrada permitida, aproveite o evento!")
#if idade <= 18 and ingresso == 524:
#    print ("Entrada permitida, aproveite o evento!")
#else:
#    print 
#if  acompanhantes == "sim":
#    print responsaveis = int (input("Digite a idade dos seus responsáveis:"))
#    print ingresso = int (input("Digite o código de entrada:"))
#elif responsaveis <= 18 and ingresso == 524:
#    print ("Entrada permitida, aproveite o evento!")
#else:
#    print ("Entrada negada, tenha uma boa!")
#    
#acompanhantes = (input("Você é menor de idade, está acompanhada dos seus responsáveis?"))
#ingresso = int (input("Digite o código de entrada:"))
