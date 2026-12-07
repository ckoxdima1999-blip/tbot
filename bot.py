import telebot
import config
from random import choice

print(config.token)

bot = telebot.TeleBot(config.token)

class Car:

    def __init__(self, year: int, color: str, car_brand: str = "mercedes"):
        self.year = year
        self.color = color
        self.car_brand = car_brand
        

    def info(self)->int:
        print("Year of car is ", self.year)
        print("Color is ", self.color)
        print("Car brand is ", self.car_brand)

# Handle '/start' and '/help'
@bot.message_handler(commands=['help', 'start'])
def send_welcome(message):
    bot.reply_to(message, """\
Hi there, I am EchoBot.\
""")

@bot.message_handler(commands=['help', 'start'])
def send_welcome(message):
    bot.reply_to(message, """\
I am here to echo your kind words back to you. Just say anything nice and I'll say the exact same thing to you!\
""")

@bot.message_handler(commands=['coin'])
def coin_handler(message):
    coin = choice(["ОРЕЛ", "РЕШКА"])
    bot.reply_to(message, coin)

@bot.message_handler(commands=['car'])
def car_handler(message):
    car = Car(year=2023, color="white", car_brand = "toyota")
    bot.reply_to(message, f"Year of car is {car.year}, Color is {car.color}, Car brand is {car.car_brand}")



# Handle all other messages with content_type 'text' (content_types defaults to ['text'])
@bot.message_handler(func=lambda message: True)
def echo_message(message):
    bot.reply_to(message, message.text)



bot.infinity_polling()

 