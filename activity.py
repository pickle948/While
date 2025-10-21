print('=== Password Entry Simulator ===')

password = 'pineapplepizza'

attempt = 0

guess = input('Enter your password: ')

while guess != password and attempt < 2:
    print('Incorrect! Try again.')
    attempt += 1
    guess = input('Enter your password: ')

if guess == password:
    print('Access Granted')
else:
    print('Access Denied')
