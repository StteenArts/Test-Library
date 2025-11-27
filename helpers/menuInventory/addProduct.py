# Import manage of products
import helpers.menuInventory.manageProducts as product

def menuAdd():
    # título, autor, categoría, precio, cantidad en stock
    on = True
    try:
        title = input('* Ingrese el Titulo del producto: ')
        author = input('* Ingrese el Author del producto: ')
        category = input('* Ingrese el Category del producto: ')
        price = 0
        stock = 0
        while on:
            if(title == ""):
                print(f'\nTitle no puede ser vacío')
                title = input('Ingrese el Titulo del producto: ')
                continue
            elif(author == ""):
                print(f'\nAuthor no puede ser vacío')
                author = input('Ingrese el Author del producto: ')
                continue
            elif(category == ""):
                print(f'\nCategory no puede ser vacío')
                category = input('Ingrese el Category del producto: ')
                continue
            elif(price <= 0):
                while True:
                    try:
                        print('\nDigite solamente numeros positivos')
                        price = float(input('Price >:'))
                        break
                    except ValueError:
                        print('El precio no puede ser letra')
                        continue
            elif(stock <= 0):
                while True:
                    try:
                        print('\nDigite solamente numeros positivos')
                        stock = int(input('Stock >: '))
                        break
                    except ValueError:
                        print('El Stock no puede ser letra')
                        continue
            else:
                product.create({
                    'title': title,
                    'author': author,
                    'category': category,
                    'price': price,
                    'stock': stock
                })
                break
    except ValueError:
        print('Los campos con * son obligatorios')
        on = True


