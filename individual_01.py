if __name__ == "__main__":
    text = input("Введите предложение: ")
    pattern = "нн"
    position = text.find(pattern)

    if position == -1:
        print("Не найдено")
    while position != -1:
        print(pattern)
        position = text.find(pattern, position + len(pattern))
