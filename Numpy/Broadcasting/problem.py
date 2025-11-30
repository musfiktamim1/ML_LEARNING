#discount code problem

my_prod_prices = [100,200,300,400,500,600,700,800,900,100]

discount = 10

final_prod_prices = []

for price in my_prod_prices:
    new_price = price - (price * discount / 100)
    final_prod_prices.append(new_price)

print(final_prod_prices)