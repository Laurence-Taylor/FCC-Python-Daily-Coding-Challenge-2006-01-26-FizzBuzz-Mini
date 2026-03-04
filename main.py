def fizz_buzz_mini(n):
    # if is divisible by both
    if n%5 == 0 and n%3==0:return 'FizzBuzz'
    # if is divisible by 5
    elif n%5 == 0: return 'Buzz'
    # if is divisible by 3
    elif n%3 == 0: return 'Fizz'
    # if is not divisible by either 3 or 5
    return str(n)

if __name__ == '__main__':
    print(fizz_buzz_mini(3))
    print('========')
    print(fizz_buzz_mini(4))
    print('========')
    print(fizz_buzz_mini(35))
    print('========')
    print(fizz_buzz_mini(75))
    print('========')
    print(fizz_buzz_mini(98))