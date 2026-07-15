# Q1
# name = 'Joanna'
#
# print ('My friend' + name +'is coming for dinner tonight')
#
# print (f'My friend {name} is coming for dinner tonight')
# -----------------

# Q2
#  Slice - The slice() function returns a slice object.You can specify where to start the slicing,
#  and where to end. You can also specify the step, which allows you to
#  e.g. slice only every other item - slice(start, end, step)
# trim.last - no function. uses strip for removing white spaces etc
# pop - a list method that removes and returns an element of a list.
# With an argument, pop() removes and returns the item at the specified index (starting from 0)
# if no arguement, default it removes last item in the list
# remove()-
# ------------------------------------------


# Q3
# cfg ="code first girls"
# print(cfg.split())
# -------------------
#
# # Q4
# total = 0
# for num in range(1,6):
#     total +=num
#     print(total)

# vat = 0.2 # 20%
# discount = 0 # GBP
#
# price = float(input("Please enter the item price: "))
# full_price = (price * vat) + price # including vat
#
# if not full_price >= 50:
#     discount = 5 # GBP
#
# total = full_price - discount
#
# print(total)
#
#
#
# vat = 0.2 # 20%
# discount = 0 # GBP
#
# price = float(input("Please enter the item price: "))
# full_price = (price * vat) + price # including vat
#
# if not full_price >= 50:
#     discount = 5 # GBP
#
# total = full_price - discount
#
# print(total)
# #
# #
# #
# vat = 0.2 # 20%
# discount = 0 # GBP
#
# price = float(input("Please enter the item price: "))
# full_price = (price * vat) + price # including vat
#
# if full_price >= 50:
#     discount = 5 # GBP
#
# total = full_price - discount
#
# print(total)
# #
# #
# #
# vat = 0.2 # 20%
# discount = 0 # GBP
#
# price = input("Please enter the item price: ")
# full_price = (price * vat) + price # including vat
#
# if not full_price >= 50:
#     discount = 5 # GBP
#
# total = full_price - discount
#
# print(total)

# total = 0
# for num in range(1, 6):
#     total += num
# print(total)
#
#
input = 15

if input % 2 != 0:
    input = input ** 2

print(input)
input = 15

# if input // 2 == 0:
#     input = input ** 2
#
# print(input)


# numbers = [num for num in range(5) if 0 < num < 4 ]
# count = 0
# result = 20
#
# while count < len(numbers):
#     result = result - numbers[count]
#     count += 1
#
# print(result)
#
# fruits = ['apple', 'mango', 'banana']
# fruits.append('prune')
# print(fruits)

# def calc_factorial(n):
#     fact = 1
#     for num in range(2, n + 1):
#         fact *= num
#     return fact
#
#
# def my_function(numbers):
#     my_container = []
#     for num in numbers:
#         my_container.append(
#         calc_factorial(num)
#         )
#     return my_container[::-1]
#
#
# result = my_function((1,2,3))
# print(result)
#
# name = "Polly" * 2 * 4
#
# print(name)
#
# dog_size = int(input('How big is the dog? '))
# if dog_size > 75:
#     print('That is a big dog')
# elif dog_size < 10:
#     print('That dog could fit in my pocket')
# elif dog_size < 25:
#     print('That is a small dog')
# else:
#     print('That is an average dog')





# dog_size = int(input('How big is the dog? '))
# if dog_size > 75:
#     print('That is a big dog')
# elif dog_size < 25:
#     print('That is a small dog')
# elif dog_size < 10:
#     print('That dog could fit in my pocket')
# else:
#     print('That is an average dog')

#
# my_dict = {
# 'dog' : 'billy',
# 'cat' : 'pepe'
# }
#
# result = [v.capitalize() for k,v in my_dict.items()]
# print(result)

# menu = ('croissant', 'coffee', 'juice')
# # menu[1] = ['tea', 'juice']
# my_dict = {
#     'Anita': [
#         {'Biology': 'A', 'Chemistry': 'A*', 'Physics': 'B'},
#         {'English': 'B', 'Literature': 'B', 'French': 'C'},
#         {'PE': 'A', 'Music': 'A', 'Food Tech': 'B'}
#     ]
# }
# for i in my_dict.keys():
#     result = type(my_dict[i])
#
# print(result)
#
#
# author= "Mahmoud Darwish"
#
# print(author[4::-1])
#
# count = 0
# while(True):
#  if count % 5 == 0:
#     print(count, end = " ")
#  if(count > 25):
#     break
#  count += 1


# vat = 0.2 # 20%
# discount = 0 # GBP
#
# price = float(input("Please enter the item price: "))
# full_price = (price * vat) + price # including vat
#
# if full_price >= 50:
#     discount = 5 # GBP
#
# total = full_price - discount
#
# print(total)
# input = 15
#
# if input % 2 != 0:
#     input = input ** 2
#
# print(input)

numbers = [num for num in range(5) if 0 < num < 4 ]
count = 0
result = 20

while count < len(numbers):
    result = result - numbers[count]
    count += 1


print(result)


def calc_factorial(n):
    fact = 1
    for num in range(2, n + 1):
        fact *= num
    return fact


def my_function(numbers):
    my_container = []
    for num in numbers:
        my_container.append(
        calc_factorial(num)
        )
    return my_container[::-1]


result = my_function((1,2,3))
print(result)

dog_size = 9
if dog_size > 75:
    print('That is a big dog')
elif dog_size < 25:
    print('That is a small dog')
elif dog_size < 10:
    print('That dog could fit in my pocket')
else:
    print('That is an average dog')


my_dict = {
'dog' : 'billy',
'cat' : 'pepe'
}

result = [v.capitalize() for k,v in my_dict.items()]
print (result)

author= "Mahmoud Darwish"

print(author[4::-1])