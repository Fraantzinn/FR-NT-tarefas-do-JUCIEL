numero = float (input("Digite um numero:"))
numero = int (numero)
valida_pos=numero>0
valida_neg=numero<0





if valida_pos: 
    print ("Seu numero é positivo")
elif valida_neg: 
    print("Seu numero é negativo")  
else:
    print ("Seu numero é igual a zero") 