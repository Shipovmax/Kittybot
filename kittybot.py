# For correct operation, create a .env file and set the variable
# TOKEN=

import logging
import os
import requests

from dotenv import load_dotenv
from telebot import TeleBot, types

load_dotenv()

secret_token = os.getenv('TOKEN')
bot = TeleBot(token=secret_token)

logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO,
)

URL = '<https://api.thecatapi.com/v1/images/search>'


def get_new_image():
    try:
        response = requests.get(URL)
        if response.status_code != 200:
            raise Exception(f'The server returned status code {response.status_code}')

        response = response.json()
    except Exception as error:
        logging.error(f'Error while requesting the primary API: {error}')
        new_url = 'https://api.thedogapi.com/v1/images/search'
        response = requests.get(new_url).json()

    random_image = response[0].get('url')
    return random_image

@bot.message_handler(commands=['newcat'])
def new_cat(message):
    chat_id = message.chat.id
    bot.send_photo(chat_id, get_new_image())

@bot.message_handler(commands=['start'])
def wake_up(message):
    chat_id = message.chat.id
    name = message.from_user.first_name
    keyboard = types.ReplyKeyboardMarkup(resize_keyboard=True)
    button = types.KeyboardButton('/newcat')
    keyboard.add(button)

    bot.send_message(
        chat_id=chat_id,
        text=f'Hello, {name}. Take a look at the kitty I found for you',
        reply_markup=keyboard,
    )

    bot.send_photo(chat_id, get_new_image())

@bot.message_handler(content_types=['text'])
def say_hi(message):
    chat = message.chat
    chat_id = chat.id
    bot.send_message(chat_id=chat_id, text='Hello, I am KittyBot!')

def main():
    bot.polling(none_stop=True)

if __name__ == '__main__':
    main()
