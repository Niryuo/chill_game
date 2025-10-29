import tkinter as tk
import random

class WheelOfFortune:
    def __init__(self, master):
        self.master = master
        master.title("Поле Чудес")

        # Настройки колеса
        self.wheel_segments = [
            {"type": "points", "value": 100},
            {"type": "points", "value": 200},
            {"type": "points", "value": 300},
            {"type": "points", "value": 400},
            {"type": "points", "value": 500},
            {"type": "points", "value": 600},
            {"type": "points", "value": 700},
            {"type": "points", "value": 800},
            {"type": "points", "value": 900},
            {"type": "bankrupt", "value": 0},
            {"type": "skip_turn", "value": 0}
        ]
        self.current_segment = None

        self.word_question_pairs = [
            ("Какое существо может задержать дыхание на 6 суток?", "скорпион"),
            ("Какая птичка является самой маленькой?", "калибри"),
            ("Как называется основная структура данных для хранения последовательности элементов в Python?", "список"),
            ("Как называется тип данных для хранения текстовых значений в Python?", "строка"),
            ("Как называется файл, который содержит инструкции на языке Python?", "модуль"),
            ("Какое блюдо является символом грузинской кухни, представляющим собой горячий соус с мясом и овощами?", "хачапури"),
            ("Какое блюдо считается национальным в Италии, где используются тонкие лепёшки теста?", "лазанья")
        ]
        self.question, self.word_to_guess = random.choice(self.word_question_pairs)
        self.guessed_letters = set()
        self.attempts = 6
        self.total_points = 0

        # Создание элементов интерфейса
        self.question_label = tk.Label(master, text=f"Вопрос: {self.question}")
        self.question_label.pack()

        self.word_label = tk.Label(master, text=self.display_word(self.word_to_guess, self.guessed_letters), font=("Arial", 24))
        self.word_label.pack()

        self.points_label = tk.Label(master, text=f"Очки: {self.total_points}")
        self.points_label.pack()

        self.spin_button = tk.Button(master, text="Вращать барабан", command=self.spin_wheel)
        self.spin_button.pack()

        self.guess_entry = tk.Entry(master)
        self.guess_entry.pack()

        self.guess_button = tk.Button(master, text="Угадать букву", command=self.guess_letter)
        self.guess_button.pack()

        self.output_label = tk.Label(master, text="")
        self.output_label.pack()

    def display_word(self, word, guessed_letters):
        return ''.join([letter if letter in guessed_letters else '*' for letter in word])

    def spin_wheel(self):
        self.current_segment = random.choice(self.wheel_segments)

        if self.current_segment["type"] == "bankrupt":
            self.output_label.config(text="Банкрот! Вы теряете все свои очки.")
            self.total_points = 0
        elif self.current_segment["type"] == "skip_turn":
            self.output_label.config(text="Пропуск хода! Вы пропускаете ход.")
            self.attempts -= 1
        else:
            self.output_label.config(text=f"Вы выиграли {self.current_segment['value']} очков!")
            self.total_points += self.current_segment['value']

        self.points_label.config(text=f"Очки: {self.total_points}")
        self.spin_button.config(state=tk.DISABLED)
        self.guess_button.config(state=tk.NORMAL)

    def guess_letter(self):
        guess = self.guess_entry.get().lower()
        self.guess_entry.delete(0, tk.END)

        if guess in self.guessed_letters:
            self.output_label.config(text="Вы уже угадали эту букву.")
        elif guess in self.word_to_guess:
            self.guessed_letters.add(guess)
            occurrences = self.word_to_guess.count(guess)
            self.total_points += occurrences * self.current_segment['value']
            self.output_label.config(text=f"Правильно! Буква {guess} встречается {occurrences} раз(а).")
            self.word_label.config(text=self.display_word(self.word_to_guess, self.guessed_letters))
            if set(self.word_to_guess) <= self.guessed_letters:
                self.output_label.config(text=f"Поздравляем! Вы угадали слово: {self.word_to_guess}")
                self.output_label.config(text=f"Ваши очки: {self.total_points}")
                self.spin_button.config(state=tk.DISABLED)
                self.guess_button.config(state=tk.DISABLED)
                self.show_prizes()
        else:
            self.attempts -= 1
            self.guessed_letters.add(guess)
            self.output_label.config(text=f"Неправильно! У вас осталось {self.attempts} попыток.")
            self.word_label.config(text=self.display_word(self.word_to_guess, self.guessed_letters))
            if self.attempts == 0:
                self.output_label.config(text=f"Вы проиграли. Загаданное слово было: {self.word_to_guess}")
                self.spin_button.config(state=tk.DISABLED)
                self.guess_button.config(state=tk.DISABLED)

        self.spin_button.config(state=tk.NORMAL)
        self.guess_button.config(state=tk.DISABLED)

    def choose_prizes(self, total_points):
        prizes = []
        if total_points >= 5000:
            prizes.append("Путешествие на двоих")
        if total_points >= 3500:
            prizes.append("Смартфон")
        if total_points >= 2000:
            prizes.append("Планшет")
        if total_points >= 1000:
            prizes.append("Подарочный сертификат")
        if total_points >= 500:
            prizes.append("Набор кухонных принадлежностей")
        if total_points >= 300:
            prizes.append("Фирменная футболка")
        return prizes

    def show_prizes(self):
        prizes = self.choose_prizes(self.total_points)
        if prizes:
            prize_text = "Вы выиграли следующие призы:\n"
            for prize in prizes:
                prize_text += "- " + prize + "\n"
            self.output_label.config(text=prize_text)
        else:
            self.output_label.config(text="К сожалению, вы не набрали достаточно очков, чтобы выиграть призы.")

def start_game():
    root = tk.Tk()
    game = WheelOfFortune(root)
    root.mainloop()

if __name__ == "__main__":
    start_game()
