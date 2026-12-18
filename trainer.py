"""Фразы и подсчёт результата."""

import random

RUSSIAN = [
    "За окном идет снег.",
    "На столе лежит новая книга.",
    "По утрам я пью горячий чай.",
    "Утром мы поедем в город.",
    "Кот спит на мягком кресле.",
    "В парке растут высокие сосны.",
    "Сегодня наша команда победила!",
    "Когда начнутся каникулы?",
    "Вечером мы смотрели фильм.",
    "На небе нет ни облака.",
    "Мы вышли на рассвете.",
    "Где лежат мои ключи?",
    "Автобус свернул за угол.",
    "На кухне пахнет хлебом.",
    "До старта пять минут!",
    "У дома открыли каток.",
    "Пора собирать рюкзак.",
    "Ветер качает ветки берёз.",
    "На часах ровно полдень.",
    "Кто забил первый гол?",
]

ENGLISH = [
    "The train leaves at noon.",
    "Can you open the window?",
    "I left my keys at home.",
    "We won the last match!",
    "She plays the piano.",
    "A bird sat on the fence.",
    "The coffee is still hot.",
    "Where is the nearest park?",
    "My bike needs a new seat.",
    "It might rain tonight.",
    "Please pass the salt.",
    "Our dog loves the snow.",
    "The bus is late again.",
    "What time is the game?",
    "We walked along the river.",
    "The lights went out.",
    "He found a silver coin.",
    "Take a seat by the door.",
    "I read before bed.",
    "That was a great shot!",
]

PHRASES = {"Русский": RUSSIAN, "Английский": ENGLISH}
unused = {"Русский": [], "Английский": []}


def next_phrase(language):
    # Перемешиваем новый набор, когда закончились все 20 фраз.
    if not unused[language]:
        unused[language] = PHRASES[language].copy()
        random.shuffle(unused[language])
    return unused[language].pop()


def count_errors(phrase, typed):
    errors = 0
    for i, letter in enumerate(typed):
        if i >= len(phrase) or letter != phrase[i]:
            errors += 1
    return errors


def result(total, errors, elapsed):
    correct = total - errors
    speed = round(correct * 60 / elapsed) if elapsed else 0
    accuracy = f"{round(correct * 100 / total)}%" if total else "—"
    return f"{speed} зн/мин    Ошибки: {errors}    Точность: {accuracy}", speed
