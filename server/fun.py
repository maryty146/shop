import random, time

chars = "01アイウエオカキクケコサシスセソ"
try:
    while True:
        line = "".join(
            random.choice(chars) if random.random() < 0.7 else " "
            for _ in range(70)
        )
        print("\033[32m" + line + "\033[0m")  # зелёный цвет
        time.sleep(0.04)
except KeyboardInterrupt:
    print("\033[0mДо встречи в Матрице 🕶️")
    