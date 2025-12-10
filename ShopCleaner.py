products = [
    {"name": "   ApPle  ", "price": 25, "mojoodi": 10, "takhfif": False},
    {"name": "  banana", "price": -5, "mojoodi": 3, "takhfif": True},
    {"name": "MANGO   ", "price": 15, "mojoodi": 0, "takhfif": False},
    {"name": "  ORANGE ", "price": 10, "mojoodi": 5, "takhfif": True}
]


def clean_name(name):
    
    parts = name.strip().lower()

    return parts

# print(clean_name(products[0]["name"]))

for p in products:
    p["name"] = clean_name(p["name"])


valid_prouduct = list(
    filter(lambda x:x["mojoodi"] > 0 and x["price"] > 0, products)
)

all_have_price = all(p["price"] > 0 for p in products)
any_takhfif = any(p["takhfif"] for p in products)


print("1.All prouduct\n2.Valid prouduct\n3.All have price\n4.Any takhfif\n")

while True:
    
    person = int(input("Enter your number >> "))
    if person == 1:
        print(p["name"] for p in products)
    elif person == 2:
        print(valid_prouduct)
    elif person == 3:
        print(all_have_price)
    elif person == 4:
        print(any_takhfif)
    else:
        print("not found")
    
    x = input("Are you continuing? (y/n)")
    if x == "n":
        print("Godd bay:)")
        break