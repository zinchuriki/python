my_dict = {}
while True:
    name = input("name please ")
    bid = input("bid please ")
    my_dict[name] = bid
    another = input("another bidder? ")

    if another == "N":
        max_key = max(my_dict, key=my_dict.get)
        val = my_dict[max_key]
        print(f"the highest bidder is {max_key} with value {val}")
        break

    print(100 * "\n")
