import os
import time
import random
import string

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

class PasswordGenerator:
    def __init__(self):
        self.digits_pool = string.digits
        self.letters_pool = string.ascii_letters
        self.symbols_pool = string.punctuation

    def _get_valid_integer(self, message):
        while True:
            try:
                value = int(input(message))
                if value < 0:
                    print('[!] Error: Number cannot be negative.')
                    continue
                return value
            except ValueError:
                print('[!] Error: Please enter a valid number.')

    def generate_password(self):
        print("--- Password Configuration ---")
        
        num_count = self._get_valid_integer('\nHow many numbers do you want in the password: ')
        let_count = self._get_valid_integer('How many letters do you want in the password: ')
        sym_count = self._get_valid_integer('How many symbols do you want in the password: ')

        if num_count == 0 and let_count == 0 and sym_count == 0:
            print('\n[!] Error: Password length cannot be 0.')
            time.sleep(2)
            return True

        chosen_digits = random.choices(self.digits_pool, k=num_count)
        chosen_letters = random.choices(self.letters_pool, k=let_count)
        chosen_symbols = random.choices(self.symbols_pool, k=sym_count)

        password_pool = chosen_digits + chosen_letters + chosen_symbols
        
        random.shuffle(password_pool)
        
        final_password = "".join(password_pool)

        clear_screen()
        print("=======================================")
        print("          PASSWORD GENERATED           ")
        print("=======================================")
        print(f'\nGenerated Password:\n👉 {final_password}')
        print("\n=======================================")
        
        return self.ask_to_continue()

    def ask_to_continue(self):
        while True:
            choice = input('\nDo you want to create another password (Yes/No)? ').strip().lower()
            if choice in ['yes', 'y']:
                return True
            elif choice in ['no', 'n']:
                return False
            else:
                print('Please enter "Yes" or "No".')

    def start(self):
        clear_screen()
        print('Welcome to:\n| Advanced Password Generator System |\n')
        
        running = True
        while running:
            running = self.generate_password()
            
        print('\nThank you for using our service. Exiting...')
        time.sleep(1.5)

if __name__ == "__main__":
    generator = PasswordGenerator()
    generator.start()
