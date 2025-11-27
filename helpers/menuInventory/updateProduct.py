from helpers.menuInventory.manageProducts import *

# Starting a variable of inventory data
INVENTORY = starting()
def menu():
    on = True
    while on:
        print('\nBusquemos el producto!')
        product = input('* Digite el titulo del producto: ')
        if(product in INVENTORY):
            print('Existe el producto se actualiza')
            updated(product,toUpdate())
            on = False
        else:
            print('-'*45)
            print('No existe el producto')
            follow = input('¿Desea volver a buscar?: S/N: ').lower()
            print('\n')
            if(follow == 's'):
                continue
            else:
                on = False
    
def toUpdate():
    print('Presione Enter en caso de no querer modificar \n')
    title = input('* Ingrese el Titulo del producto: ')
    author = input('* Ingrese el Author del producto: ')
    category = input('* Ingrese el Category del producto: ')
    while True:
        try:
            price = float(input('Precio: '))
            stock = int(input('Stock: '))
        
            data = {
            'title': title,
            'author': author,
            'category': category,
            'price': price,
            'stock': stock
            }
            return data

        except ValueError:
            print('Valor no valido intente nuevamente!')
            continue





# updated(product)
    
