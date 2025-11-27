from helpers.menuInventory.manageProducts import starting
from helpers.manageSales.manageSales import *

INVENTORY = starting()

def discount(sale):
    # Make the validate if exist product in inventory
    for c, i in INVENTORY.items():
        # When find the product correctly update the stock
        if(c == sale['product']):
            updatedStockInventory(c, sale['quantity'])
            break
        else:
            continue
