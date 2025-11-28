product_inventory={
    "Tablet":20,
    "Laptop":15,
    "Smartwatch":8,
    "Smartphones":30
}
print("1.Products",product_inventory)

#adding & updating products
product_inventory["Camera"]=10
product_inventory["Laptop"]=12

print("2.Adding and updating existing product",product_inventory)

#fuction for returning products with low stock
def low_stock_products(inventory):
 return{product:quantity for product,quantity in inventory.items() if quantity<10}
low_stock=low_stock_products(product_inventory)
print("3.Low stork",low_stock)

#delete discontinued item
del product_inventory["Smartphones"]
print("4.After deleting Smartphones",product_inventory)

#print each product & quantity

for product,quantity in product_inventory.items():
  print(f"{product}:{quantity}")  