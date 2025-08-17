from translate import Translator

# Создаем переводчика с русского на английский
translator = Translator(from_lang="ru", to_lang="en")

# Переводим текст
translation = translator.translate("Сколько яблок на столе?")
print(translation)  # Hello, how are you?