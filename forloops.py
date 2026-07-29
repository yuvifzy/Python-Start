import random

marks = [140, 50, 20, 29, 102, 129, 105, 150, 148,
         139, 132, 123, 137, 138, 133, 147, 80, 30, 23]

max = 0
for i in marks:
    if max < i:
        max = i
print(max)

sum = 0
for i in marks:
    sum += i
print(sum)

gauss = 0
for i in range(1, 101):
    gauss += i
print(gauss)

for i in range(1, 101):
    print(i)
    if i % 3 == 0 and i % 5 == 0:
        print("FizzBuzz")
    elif i % 3 == 0:
        print("Fizz")
    elif i % 5 == 0:
        print("Buzz")
