name=input("Please enter your name: ")
ID=input("Please enter your student ID: ")
print(name)
print(ID)

number1=int(input("Please enter a whole number: "))
number2=int(input("Please enter another whole number: "))
addition=number1 + number2
multiply=number1 * number2
subtraction=number2 - number1

print(f'The numbers {number1} and {number2} will have these calculations: ')
print(f'{number1} + {number2} is: {addition:,.2f}')
print(f'{number1} * {number2} is: {multiply:,.2f}')
print(f'{number2} - {number1} is: {subtraction:,.2f}')

if number1 > number2:
    print(f'{number1} is greater than {number2}')
elif number1<number2:
    print(f'{number1} is less than {number2}')
elif number1==number2:
    print(f'{number1} and {number2} are equal')
