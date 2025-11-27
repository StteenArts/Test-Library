import json
from helpers.menuInventory.manageProducts import starting, saveProduct

ARCHIVO = 'helpers/sales.json'
INVENTORY = starting()

def getSales():
    try:
        with open(ARCHIVO, "r") as file:
            return json.load(file)
    except (FileNotFoundError, json.JSONDecodeError):
        return {}

# Funcion para crear nuevos registros en formato JSON recibe una lista de diccionario   
def create(sale):
    # Starting the dataBase inventory.json
    data = getSales()
    data[sale['client']] = sale

    # Use the function save() to upload the data for inventory.json
    save(data)
    # Send notification of created
    print('Sale created! Successfully')

def readSales():
    data = getSales()
    if(data):
        print(f"\n{'CLIENTE':15} | {'PRODUCTO':20} | {'FECHA':30} | {'DESCUENTO':30} | {'CANTIDAD':15}")
        for k, d in data.items():
            show_list_sale([d])
    else:
        print('Aun no existen datos')
        return

# La función debe recibir un diccionario
def save(data):
    with open(ARCHIVO, "w") as file:
        # el parametro indent=4 crea sangrias y hace que quede legible
        json.dump(data, file, indent=4)

def updatedStockInventory(title, quantity = None):
    data = INVENTORY

    if(title in data):
        if(quantity):
            data[title]['stock'] = data[title]['stock'] - quantity
        saveProduct(data)
        print(f'Producto {title} Actualizado Stock actual!!: {data[title]['stock']}')
    else:
        print(f'Producto {title} No tuvo nada para actualizar!') 

def show_list_sale(data):
    if(data):
        print("-" * 130)
        for p in data:
            print(f"{p['client']:15} | {p['product']:20} | {p['date']:30} | {p['discount']:30} | {p['quantity']:15}")
        print('\n')
    else:
        print('NO EXISTE EL PRODUCTO')
