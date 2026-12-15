def find_top_seller(products: dict, sales: dict) -> str:
    max_tushum=0
    max_mahsulot=""
    for product in products:
        tushum=products[product]*sales[product]
        if tushum>max_tushum:
            max_tushum=tushum
            max_mahsulot=product
    return max_mahsulot


print(find_top_seller(
    {"Olma": 5000, "Banan": 8000, "Uzum": 7000},
    {"Olma": 10,   "Banan": 5,    "Uzum": 8}
))