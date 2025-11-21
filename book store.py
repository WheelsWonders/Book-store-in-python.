Book_store = {

    1: {"Name": "Twilight",           "price": "$7.50"},
    2: {"Name": "Rich Dad, Poor Dad", "price": "$5"},
    3: {"Name": "The Hunger Games",   "price": "$4.50"},
    4: {"Name": "Brave New World",    "price": "$11"},
    5: {"Name": "The Book Thief",     "price": "$12"},
    6: {"Name": "Atomic Habits",      "price": "20"},
    7: {"Name": "The Snow Day",       "price": "$44"},
}


for names, info in Book_store.items():
    print(names, ">>", info, )

while True:
    purchasing = (int(input("\nWhich book do you want to buy? ")))
    if purchasing in Book_store:
        print("Here's your Book.", Book_store[purchasing]["Name"])
        break
    else:
        print("Please type the correct S.no")