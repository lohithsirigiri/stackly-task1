print('Hello', 'World', 'Welcome', 'Python', sep=' ', end='\n')
print('Laptop', 'Mouse', 'Keyboard', sep=' | ')
name, age, city = 'Ravi', 22, 'Chennai'
print(name, age, city, sep='-')
name, age, student = 'Meena', 20, True
print(name, age, student)
word = 'Python'
print(word[0], word[2], word[-1])
print(25 + 10, 50 - 20, 8 * 5, 100 / 10, 10 % 3, 2 ** 4, 20 // 3)
print(3 + 2 * 5 ** 2)
num = 50
num += 25
print(num)
num = 100
num /= 10
print(num)
print(10 > 5, 20 < 15, 5 == 5, 10 != 8, 7 >= 7, 6 <= 2)
a, b = 'apple', 'Apple'
print(a == b)
print(10 > 5 and 5 == 5)
print(5 > 10 or 10 == 10)
print(not(5 > 2))
nums = [10, 20, 30, 40, 50]
print(20 in nums, 60 in nums, 30 not in nums)
a, b = 10, 20
a, b = b, a
print(f'a={a}, b={b}')
a, b = 6, 3
print(a ^ b)