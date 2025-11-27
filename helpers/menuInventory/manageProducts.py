import json
ARCHIVO = 'helpers/inventory.json'

def starting():
    try:
        with open(ARCHIVO, "r") as file:
            return json.load(file)
    except (FileNotFoundError, json.JSONDecodeError):
        return {}
    
# La función debe recibir un diccionario
def saveProduct(data):
    with open(ARCHIVO, "w") as file:
        # el parametro indent=4 crea sangrias y hace que quede legible
        json.dump(data, file, indent=4)

# Funcion para crear nuevos registros en formato JSON recibe una lista de diccionario   
def create(product):
    # Starting the dataBase inventory.json
    data = starting()
    data[product['title']] = product

    # Use the function save() to upload the data for inventory.json
    saveProduct(data)
    # Send notification of created
    print('Product creada! Exitosamente')


# A function to get and show to user a list of there inventory
def list():
    data = starting()
    if(data):
        for cod, info in data.items():
            show_format_list([info])
    else:
        print('No existen aun productos!')

def read(product):
    data = starting()
    if(product in data):
        print('Existe')
    else:
        print('No existe')

# The function for updates a inventory product
def updated(title, product):
    data = starting()

    if(title in data):
        if(product['author']):
            data[title]['author'] = product['author']
        if(product['category']):
            data[title]['category'] = product['category']
        if(product['price']):
            data[title]['price'] = product['price']
        if(product['stock']):
            data[title]['stock'] = product['stock']
        saveProduct(data)
        print(f'\nProducto {title} Guardado exitosamente!!\n')
    else:
        print(f'\nProducto {title} no fue Encontrado!\n')

def deleteProduct(title):
    data = starting()
    if(existProduct(title) == True):
        for c,d in data.items():
            if(c == title):
                sure = input(f'¿Seguro desea eliminar el registro {d['title']} | S/N >:')
                if(sure == 's'):
                    del data[c]
                    saveProduct(data)
                    print(f'\nProducto: {title} Ha sido eliminado!\n')
                    break
                else:
                    print('Volviendo al menú')
                    break
            else:
                continue
    else:
        print(f'Lo siento no existe este titulo: {title}\n')

def existProduct(title):
    data = starting()
    if(title in data):
        return True
    else:
        return False

# The function to show list form table
def show_format_list(data):
    print("-" * 120)
    for p in data:
        print(f"{p['title']:15} | {p['author']:30} | {p['category']:30} | {p['price']:15} | {p['stock']:15}")
    print('\n')

def getProduct(title):
    inventory = starting()
    exist = existProduct(title)
    if(exist == True):
        for c,i in inventory.items():
            if(c == title):
                return inventory[c]
            else:
                continue
    else:
        print(f'Lo sentimos, no encontramos {title}.\n')

            
