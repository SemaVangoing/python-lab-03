if __name__ == "__main__":
    text = input("Введите предложение: ")
    first = text.find(",")

    if first == -1:
        print("Не найдено")
    else:
        second = text.find(",", first + 1)
        if second == -1:
            result = text[first + 1:]
        else:
            result = text[first + 1:second]
        print(f"Результат: {result!r}")
