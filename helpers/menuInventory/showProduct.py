from helpers.menuInventory.manageProducts import show_format_list, getProduct

def showProduct():
    try:
        title = input('Ingrese el titulo del producto: ')
        product = getProduct(title)
        if(product):
            show_format_list([product])
        else:
            print('El producto no existe')
    except ValueError:
        print('Lo siento valor invalido!')
    