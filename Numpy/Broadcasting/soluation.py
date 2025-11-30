import numpy as np

my_prod_prices_lst = [100,200,300,400,500,600,700,800,900,100]
discount = 10
my_prod_prices_arr = np.array(my_prod_prices_lst)

print(my_prod_prices_arr - (my_prod_prices_arr * discount/100))
