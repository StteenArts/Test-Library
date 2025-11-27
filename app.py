# Import modules for menu of the options
from helpers.menuInventory import inventoryMenu
from helpers.manageSales import salesMenu
# Crear bucle principal para menú inicial
while True:
    try:
        print('*** MENÚ SIG OF RIWI*** \n')
        print('*'*45)
        print('-> 1. Gestión del inventario')
        print('-> 2. Registro de Ventas')
        print('-> 3. Módulo de reportes \n')
        print('-'*45)
        print('-> 9. Salir del sistema')
        print('*'*45)
        print('\nEliga un número para continuar')
        goMenu = int(input('>: '))

        # Registrar, consultar, actualizar y eliminar productos
        if(goMenu == 1):
            # El menu se muestra al entrar a la función
            inventoryMenu.manageInventory()
        elif(goMenu == 2):
            # El menu se vuelve interactivo al entrar a la función
            salesMenu.showMenu()
        elif(goMenu == 9):
            print('Saliendo del sistema. Hasta Luego!\n')
            break
        else:
            raise ValueError
    except ValueError:
        print('Valor invalido!. Intente nuevamente (MENÚ PRINCIPAL)')
        continue