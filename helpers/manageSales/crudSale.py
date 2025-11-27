from helpers.menuInventory.manageProducts import *
from helpers.manageSales.manageSales import * 
import helpers.manageSales.discountStock as stockLess

from datetime import datetime

INVENTORY = starting()
SALES = getSales()

def addSale():
    while True:
        nameProduct = input('Digite el titulo del producto: ')
        # Save the product on a list
        product = []
        key = ""
        if(existProduct(nameProduct) == True):
            for c,i in INVENTORY.items():
                if(c == nameProduct):
                    product = i
                    key = c
                else:
                    continue
        else:
            print('Lo sentimos ese producto no existe!.')
            follow = input('\n ¿Desea volver a registrar? S/N: ').lower()
            if(follow == 's'):
                continue
            else:
                print('\n Volviendo al submenu!...\n')
                break

        # Request of client data
        client = input('Digite el nombre del cliente: ')
        quantity = int(input('Digite la cantidad vendida: '))
        date = datetime.now()
        print(datetime.now().strftime("%I:%M%p on %B %d, %Y"))
        break
        # Validate if stock is good
        if(product['stock'] >= quantity):
            # Question if apply one discount 
            applyDiscount = input('¿Aplica descuento? S/N: ').lower()
            
            if(applyDiscount == 's'):
                print('\nIngrese el porcentaje de descuento')
                discount = int(input('>: %'))
                sale = {
                        'client': client,
                        'product': key,
                        'quantity': quantity,
                        'date': date.isoformat(),
                        'discount': discount,
                        }
                updateStock(sale)
                print('Ya paso la funcion porcentaje')
                break
            elif(applyDiscount == 'n'):
                sale = {
                    'client': client,
                    'product': key,
                    'quantity': quantity,
                    'date': date.isoformat(),
                    'discount': 'N/A',
                }
                updateStock(sale)
                print('Ya paso la funcion no porcentaje')
                break
            else:
                print('Valor invalido')
                continue
        else:
            print(f'La cantidad solicitada es mayor del stock actual: {product['stock']}')
            follow = input('¿Desea registrar otra venta? S/N: ').lower()
            if(follow == 's'):
                continue
            else:
                break

def updateStock(sale):
    # Discount inventory Stock
    stockLess.discount(sale)
    # Return value of the register sale
    create(sale)
    print(f'!La venta con: {sale['client']} ha sido registrada Existosamente!')
    