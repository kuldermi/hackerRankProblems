numbers = [1, 2, 3,6]
squared_evens= []

# for n in numbers:
#     if n % 2 == 0:
#         squared_evens.append(n * n)
#         # print(f"{n} is even")
# print(squared_evens)

squared_evens = [n * n for n in numbers if n %2 == 0]

print(squared_evens)