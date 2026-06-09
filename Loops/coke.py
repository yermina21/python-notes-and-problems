allow = [5,10,25]
value = 50
print(f"Amount Due: {value}")
while value > 0:
    text = int(input("Insert Coin: "))
    minus = value - text
    if text in allow and text >= value:
        print(f"change Owed: {text - value}")
        break
    elif text in allow:
        print(f"Amount Due: {minus}")
        value = value - text


# option

"""
amount = 50

while amount > 0:
    print("Amount Due:", amount)

    coin = int(input("Insert Coin: "))

    if coin == 25 or coin == 10 or coin == 5:
        amount -= coin

print("Change Owed:", abs(amount))

"""

    

   

