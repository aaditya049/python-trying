import time
import random
import datetime

bot_name: str = 'Sanjay Kumar'
print(f'{bot_name}: Hello! How can I help you?')

while True:
    user_input: str = input('You: ').lower()

    if user_input in ['hi', 'hello']:
        print(f'{bot_name}: Hey! How can I help you?')

    elif user_input == 'bye':
        print(f'{bot_name}: Bye! Take care!')
        break

    elif user_input in ['chutiya', 'bc', 'behenchod', 'madharchod', 'mc', 'bhosdk', 'bsdk']:
        print(f'{bot_name}: Aisa nahi bolte bachhe.')

    elif user_input == 'time':
        print(f'{bot_name}: Time is {datetime.datetime.now().strftime("%H:%M:%S")}')

    elif user_input == 'date':
        print(f'{bot_name}: Date is {datetime.datetime.now().strftime("%d-%m-%Y")}')

    elif user_input == 'joke':
        print(f'{bot_name}: Why do programmers prefer dark mode? Because light attracts bugs 😄')

    elif user_input == 'fact':
        print(f'{bot_name}: {random.choice(facts)}')


    else:
        print(f'{bot_name}: Kyu nahi ho rahi padhai!')

