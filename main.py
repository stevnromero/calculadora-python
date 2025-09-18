def main():
    print("Hello learners!")

if __name__ == "__main__":
    main()


def addmultiplenumbers(numbers):
    return sum(numbers)
print(addmultiplenumbers([12]))


def multiplymultiplenumbers(numbers):
    result = 1
    for n in numbers:
        result *= n
    return result
print(multiplymultiplenumbers([12]))


def isiteven(number):
    return number % 2 == 0
isiteven(15)


def isitaninteger(num):
    return isinstance(num, int)
print(isitaninteger(12))