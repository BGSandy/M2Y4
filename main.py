import telebot
from telebot.types import InlineKeyboardMarkup, InlineKeyboardButton
from config import TOKEN
from text_analyzer import TextAnalysis

bot = telebot.TeleBot(TOKEN)

def gen_markup_for_text():
        markup = InlineKeyboardMarkup()
        markup.row_width = 1
        markup.add(InlineKeyboardButton('Получить ответ', callback_data='text_ans'),
                   InlineKeyboardButton('Перевести сообщение', callback_data='text_translate'))
        
        return markup


@bot.callback_query_handler(func=lambda call: True)
def callback_query(call):
    if "text" in call.data:
        username = call.from_user.username
        history = TextAnalysis.memory[username]
        if history:
            obj = TextAnalysis.memory[username][-1]
            if call.data == "text_ans":
                bot.send_message(call.message.chat.id, obj.response)
            elif call.data == "text_translate":
                bot.send_message(call.message.chat.id, obj.translation)
        else:
            # Список пуст, сообщаем об этом пользователю или делаем что-то другое
            bot.send_message(call.message.chat.id, "Нет истории сообщений для анализа.")
     



@bot.message_handler(func=lambda message: True)
def handle_message(message):
    # Дополнительное задание
    username = message.from_user.username
    analysis_result = TextAnalysis(message.text, username) # Создаем объект TextAnalysis
    TextAnalysis.memory[username].append(analysis_result)  # Добавляем результат анализа в memory
    bot.send_message(message.chat.id, f"Я получил твое сообщение! Что ты хочешь с ним сделать?", reply_markup=gen_markup_for_text())


bot.infinity_polling(none_stop=True)
