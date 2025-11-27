import helpers.menuInventory.addProduct as menuAddProduct
import helpers.menuInventory.updateProduct as menuUpdateProduct
import helpers.menuInventory.listProducts as menulistProduct
import helpers.menuInventory.showProduct as menuShowProduct
import helpers.menuInventory.manageProducts as manage

def manageInventory():
    on = True
    while on:
        try:
            print('*** MENÚ DE GESTION DE INVENTARIO ***\n')
            print('-'*45)
            print('=> 1. Registar producto')
            print('=> 2. Actualizar producto')
            print('=> 3. Consultar productos')
            print('=> 4. ver producto')
            print('=> 5. Eliminar\n')
            print('-'*45)
            print('=> 9. Volver al menu principal\n')
            print('Ingrese un numero del menú')
            option = int(input('>:'))

            if(option == 1):
                menuAddProduct.menuAdd()
            elif(option == 2):
                menuUpdateProduct.menu()
                break
            elif(option == 3):
                print(f"{'TITLE':15} | {'AUTHOR':30} | {'CATEGORY':30} | {'PRICE':15} | {'STOCK':15}")
                menulistProduct.listProducts()
            elif(option == 4):
                menuShowProduct.showProduct()
            elif(option == 5):
                title = input('¿Cuál es el titulo que desea eliminar?: ')
                manage.deleteProduct(title)
            elif(option == 9):
                print('Volviendo al menú principal\n')
                on = False
        except ValueError:
            print('\nValor invalido!. Intente nuevamente (MENU DE INVENTARIO)\n')
            continue
        else:
            print('*'*50)
            print('Volviendo al menu de inventario!')
            print('*'*50)
            print('\n')
            continue