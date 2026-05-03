import random
import string

print('| Welcome to the password generator |\n')

def create_password():
       def get_number(message):
              while True:
                     try:
                            return int(input(message))
                     except ValueError:
                            print('Please enter a number')

       numbers = get_number('\nHow many numbers do you want in the password: ')
       letters = get_number('How many letters do you want in the password: ')
       symbols = get_number('How many symbols do you want in the password: ')

       number = random.choices(string.digits, k= numbers)
       letter = random.choices(string.ascii_letters, k= letters)
       symbol = random.choices(string.punctuation, k= symbols)


       password = (number) + (letter) + (symbol)
       password_list = list(password)

       random.shuffle(password_list)
       password = "".join(password_list)

       print(f'\nGenerated password:\n{password}')

create_password()

while True:
       create_another_password = input('\nDo you want to create another password(Yes/No)? ').lower()
       if create_another_password not in ['yes', 'no']:
              print('Please enter "Yes" or "No"')
       elif create_another_password == 'no':
              print('Thank you for using our service\nExiting...')
       else:
              create_password()
       