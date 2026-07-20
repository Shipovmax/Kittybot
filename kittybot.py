# For correct operation, create a .env file and set the variable
# TOKEN=

import logging
import os
from typing import Optional

import requests
from dotenv import load_dotenv
from telebot import TeleBot, types

load_dotenv()

secret_token = os.getenv("TOKEN")
bot = TeleBot(token=secret_token)

logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO,
)

# NOTE: no angle brackets around the URL — a literal '<'/'>' in the string
# makes every request fail and silently forces the dog-API fallback below.
URL = "https://api.thecatapi.com/v1/images/search"
FALLBACK_URL = "https://api.thedogapi.com/v1/images/search"
REQUEST_TIMEOUT_SECONDS = 10


def get_new_image() -> Optional[str]:
    """Fetch a random animal image URL.

    Tries The Cat API first; on any failure (network error, non-200 status,
    unexpected payload) falls back to The Dog API.

    Returns:
        The image URL, or None if both the primary and fallback APIs fail.
    """
    try:
        response = requests.get(URL, timeout=REQUEST_TIMEOUT_SECONDS)
        response.raise_for_status()
        payload = response.json()
        return payload[0].get("url")
    except (requests.RequestException, ValueError, IndexError, KeyError) as error:
        logging.error(f"Error while requesting the primary API: {error}")

    try:
        response = requests.get(FALLBACK_URL, timeout=REQUEST_TIMEOUT_SECONDS)
        response.raise_for_status()
        payload = response.json()
        return payload[0].get("url")
    except (requests.RequestException, ValueError, IndexError, KeyError) as error:
        logging.error(f"Error while requesting the fallback API: {error}")
        return None


@bot.message_handler(commands=["newcat"])
def new_cat(message: types.Message) -> None:
    chat_id = message.chat.id
    image_url = get_new_image()
    if image_url is None:
        bot.send_message(
            chat_id=chat_id,
            text="Sorry, no photo available right now — please try again later.",
        )
        return
    try:
        bot.send_photo(chat_id, image_url)
    except Exception as error:
        logging.error(f"Failed to send photo to chat {chat_id}: {error}")
        bot.send_message(
            chat_id=chat_id, text="Sorry, something went wrong while sending the photo."
        )


@bot.message_handler(commands=["start"])
def wake_up(message: types.Message) -> None:
    chat_id = message.chat.id
    name = message.from_user.first_name
    keyboard = types.ReplyKeyboardMarkup(resize_keyboard=True)
    button = types.KeyboardButton("/newcat")
    keyboard.add(button)

    bot.send_message(
        chat_id=chat_id,
        text=f"Hello, {name}. Take a look at the kitty I found for you",
        reply_markup=keyboard,
    )

    image_url = get_new_image()
    if image_url is None:
        bot.send_message(
            chat_id=chat_id,
            text="Sorry, no photo available right now — please try again later.",
        )
        return
    try:
        bot.send_photo(chat_id, image_url)
    except Exception as error:
        logging.error(f"Failed to send photo to chat {chat_id}: {error}")
        bot.send_message(
            chat_id=chat_id, text="Sorry, something went wrong while sending the photo."
        )


@bot.message_handler(content_types=["text"])
def say_hi(message: types.Message) -> None:
    chat = message.chat
    chat_id = chat.id
    bot.send_message(chat_id=chat_id, text="Hello, I am KittyBot!")


def main() -> None:
    bot.polling(none_stop=True)


if __name__ == "__main__":
    main()
