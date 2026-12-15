if __name__ == "__main__":
    word = input("Введите слово: ")
    result = word[1:] + word[:1]
    print(f"Результат: {result!r}")
