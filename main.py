import sounddevice as sd
import numpy as np
import scipy.io.wavfile as wav
import speech_recognition as sr
import random
from googletrans import Translator

duration = 5  # секунды записи
sample_rate = 44100
score = 0
errors = 0

words_by_level = {
    "easy": ["кот", "собака", "яблоко", "молоко", "солнце"],
    "medium": ["банан", "школа", "друг", "окно", "жёлтый"],
    "hard": ["технология", "университет", "информация", "произношение", "воображение"]
}

print("Выберите урованиь сложности: Easy, Medium, Hard.")
level = input().lower()
while level not in words_by_level:
    print("Уровень не найден :( попроуйте еще раз")
    print("Выберите урованиь сложности: Easy, Medium, Hard.")
    level = input().lower()

word_list = words_by_level[level]
random.shuffle(word_list)

print("Вы выбрали уровень:", level)
print("Условия использования: на экране появится слово на русском, вам надо озвучить перевод на Английском (Англ; Eng.) ")

recognizer = sr.Recognizer()
translator = Translator()

for word in word_list:
    print(word)
    print("Слушаю...")
    recording = sd.rec(
        int(duration * sample_rate),  # длительность записи в сэмплах
        samplerate=sample_rate,  # частота дискретизации
        channels=1,  # 1 — это моно
        dtype="int16")  # формат аудиоданных
    sd.wait()  # ждём завершения записи

    wav.write("output.wav", sample_rate, recording)
    print("Запись завершена, обрабатываем...")

    try:
        with sr.AudioFile("output.wav") as source:
            audio = recognizer.record(source)
        text = recognizer.recognize_google(audio, language="en-us").lower()
        print("Одна из ваших записей:", text)

        translated = translator.translate(word, src='ru', dest='en').text.lower()
        print("🌍 Перевод на Английский:", translated)
        if text == translated:
            score += 1
            print("Правильный ответ, +1 балл")
        else:
            errors += 1
        if errors >= 3:
            print("Игра окончена :(")
            break

    except sr.UnknownValueError:  # - если Google не понял речь (шум, молчание)
        print("Не удалось распознать речь.")
    except sr.RequestError as e:  # - если нет интернета или API недоступен
        print(f"Ошибка сервиса: {e}")

print(" Конец игры, ваше количество баллов:", score)