prices = [100,200,300,400]

new_prices = list(map(lambda x:x + (x*10/100),prices))

print("Original Prices:",prices)
print("Updated Prices:",new_prices)