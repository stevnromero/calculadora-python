def addmultiplenumbers(numbers):
    return sum(numbers)


def multiplymultiplenumbers(numbers):
    result = 1
    for n in numbers:
        result *= n
    return result


def isiteven(number):
    if isinstance(number, int):
        return number % 2 == 0
    return False

def isitaninteger(number):
    if isinstance(number, int):
        return True
    return False


def main():
    print("Hello learners!")
    print(addmultiplenumbers([1,2,5,7]))
    print(multiplymultiplenumbers([2,4,2]))
    print(isiteven(12))
    print(isitaninteger(8))

if __name__ == "__main__":
    main()
