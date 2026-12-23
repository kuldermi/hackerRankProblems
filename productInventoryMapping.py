products = ["Mac", "Linux", "Windows", "Solaris"]

prices = [15, 600, 5, 80]

product_prices = {}
# for product, price in zip(products, prices):
#     if price > 50:
#         product_prices[product] = price

product_prices = {product : price for product, price in zip(products, prices) if price > 50}
print(product_prices)