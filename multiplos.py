def contar_multiplos()->None:
    
    multiplos = 0
    lista_multiplos = []
    for i in range(1,101):
        if i % 3 == 0:
            print(i , 'es multiplo de 3')
            lista_multiplos.append(i)
            multiplos +=1
            
        else:            
            print(i)
    
    print('El total de multiplos de 3 que hay del 1 al 100 son:' , multiplos)
    print('Los multiplos de 3 del 1 al 100 son:' , lista_multiplos)
    

contar_multiplos()