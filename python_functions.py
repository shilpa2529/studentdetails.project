def checknumbers(nums):
    try:
        for i in nums:
            float(i)
        return True
    except ValueError:
        return False

def addToNumbers():
    a = input("Enter first number: ")
    b = input("Enter second number: ")
    numbers = [a, b]
    if checknumbers(numbers):
        result = float(a) + float(b)
        print(f"Addition of numbers: {result}\n")
    else:
        print("Enter valid numbers!\n")

def checkEvenOdd():
    numbers = input("Enter numbers: ").split()
    if checknumbers(numbers):
        for i in numbers:
            num = int(i)
            if num % 2 == 0:
                print(f"{num} is even\n")
            else:
                print(f"{num} is odd\n")
    else:
        print("Enter valid numbers!\n")

def maxnumber():
    numbers = input("Enter three numbers separated by space: ").split()
    if len(numbers) != 3 or not checknumbers(numbers):
        print("Enter three valid numbers!\n")
    else:
        a, b, c = map(float, numbers)
        print(f"Maximum number: {max(a, b, c)}\n")

def countVowels():
    word = input("Enter a sentence/word: ").lower()
    count=0
    for i in word:
        if i in "aeiou":
            count+=1
    print(f"Number of vowels: {count}\n")

def reverseString():
    word = input("Enter a word: ")
    res=word[::-1]
    print(f"Reversed string: {res}\n")

def checkPalindrome():
    word = input("Enter a word: ")
    if word == word[::-1]:
        print(f"{word} is a palindrome\n")
    else:
        print(f"{word} is not a palindrome\n")

def factorial():
    n = input("Enter a number: ")
    if n.isdigit():
        n = int(n)
        result = 1
        for i in range(1, n + 1):
            result *= i
        print(f"Factorial of {n}: {result}\n")
    else:
        print("Enter a valid positive integer!\n")

def temperatureConversion():
    temp = input("Enter temperature in celsius: ")
    
    try:
        temp = float(temp)
        celsius_to_fahrenheit = (9/5) * temp + 32
        celsius_to_kelvin = temp + 273.15
        
        print(f"Temperature in Fahrenheit = {celsius_to_fahrenheit} F")
        print(f"Temperature in Kelvin = {celsius_to_kelvin} K")
        
    except ValueError:
        print("Enter valid numeric input")

def simpleInterest():
    try:
        p = float(input("Enter principal amount: "))
        t = float(input("Enter time in years: "))
        r = float(input("Enter rate of interest (% per year): "))
        result = (p * t * r) / 100
        print(f"Simple interest: {result}\n")
    except ValueError:
        print("Enter valid numeric input!\n")

def wordCount():
    sentence = input("Enter a sentence: ")
    words = sentence.split()
    res=len(words)
    print(f"Number of words: {res}\n")

def results():
    while True:
        print("---- Calculations----")
        print("1. Add two numbers")
        print("2. Check even/odd")
        print("3. Maximum of three numbers")
        print("4. Count vowels")
        print("5. Reverse a string")
        print("6. Check palindrome")
        print("7. Factorial")
        print("8 Temperature conversion")
        print("9. Simple interest")
        print("10. Word count")
        print("11. Exit")

        choice = input("Enter your choice: ")
        
        if choice == "1":
            addToNumbers()
        elif choice == "2":
            checkEvenOdd()
        elif choice == "3":
            maxnumber()
        elif choice == "4":
            countVowels()
        elif choice == "5":
            reverseString()
        elif choice == "6":
            checkPalindrome()
        elif choice == "7":
            factorial()
        elif choice == "8":
            temperatureConversion()
        elif choice == "9":
            simpleInterest()
        elif choice == "10":
            wordCount()
        elif choice == "11":
            print("Exiting program.")
            break
        else:
            print("Invalid choice. Try again.\n")

results()