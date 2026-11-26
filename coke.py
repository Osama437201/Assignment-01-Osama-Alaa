

amount = 0

while amount < 50:
    print("Amount Due:", 50 - amount)
    coin = int(input("Insert Coin: "))

    if coin == 25 or coin == 10 or coin == 5:
        amount += coin

print("Change Owed:", amount - 50)

