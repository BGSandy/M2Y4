import requests
from collections import defaultdict
from translate import Translator
# Задание №5
class TextAnalysis:
    memory = defaultdict(list)  # memory = {username:[data, data, data...]}
    qwestions = {  # Добавляем словарь с вопросами и ответами
        'как тебя зовут': "Я супер-крутой бот и мое предназначение помогать тебе!",
        'сколько тебе лет': "Это слишком философский вопрос"
    }

    def __init__(self, text, owner):
        self.text = text
            # ... остальной код ...
    

class TextAnalysis():   
    
    # Задание №1
    memory = defaultdict(list)
    
    def __init__(self, text, owner):

        # Задание №2

        self.text = text
        self.translation = self.__translate(self.text, "ru", "en")

        # Задание №6
        self.response = self.get_answer()

    
        def get_answer(self):
            if self.text.lower() in self.qwestions.keys():  # Проверяем, есть ли вопрос в словаре
                res = self.qwestions[self.text.lower()]  # Получаем ответ из словаря
            else:
                res = self.__translate("I don't know how to help", "ru", "en") # Если вопроса нет, возвращаем стандартный ответ
            return res
    


    def __translate(self, text, from_lang, to_lang):
        try:
            # Задание №4
            translator = Translator(from_lang=from_lang, to_lang=to_lang)
            return translator.translate(text)
        except:
            return "Перевод не удался"