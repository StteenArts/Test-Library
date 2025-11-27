from helpers.manageSales.crudSale import addSale, readSales

# Muestra el menu de gestion de ventas
def showMenu():
    while True:
        print('\n*** MENÚ GESTION DE VENTAS ***\n')
        print('-'*45)
        print('\n1. Registrar venta')
        print('2. Ver registros de ventas\n')
        print('*'*40)
        print('9. Salir del sistema\n')
        print('-'*45)
        opt = int(input('>:'))
        if(opt == 1):
            addSale()
        elif(opt == 2):
            readSales()
        elif(opt == 9):
            break
        else:
            print('Volver al menu')
            continue