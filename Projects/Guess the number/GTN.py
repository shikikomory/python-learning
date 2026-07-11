import random
secret_number = random.randint(1, 10)
print("Я загадал число от 1 до 10!")
guess = int(input("Введите число: "))
while guess != secret_number:
    print("❌ Не угадал. Попробуй еще.")
    guess = int(input("Введите число: "))
print("🎉 Поздравляю! Ты угадал!")