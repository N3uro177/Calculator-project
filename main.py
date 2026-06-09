def addmultiplenumbers(numbers):
    return sum(numbers)

def multiplymultiplenumbers(numbers):
    result = 1
    for number in numbers:
        result *= number
    return result

def isitaninteger(num):
    return num % 1 == 0

def isiteven(num):
    return isitaninteger(num) and num % 2 == 0

def main():
    print("Calculator ready!")

if __name__ == "__main__":
    main()