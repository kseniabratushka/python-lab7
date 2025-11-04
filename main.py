try:
    with open("TF7_1.txt", "w", encoding="utf-8") as file1:
        file1.write("На вулиці тихо і тепло. У саду стоїть стара ванна, повна листя.\n")
        file1.write("Маленька білка стрибала між гіллям, шукаючи горіхи.\n")
        file1.write("Ввечері всі зібралися вдома пити чай і слухати музику.\n")
    print("Файл TF7_1.txt успішно створено.")
except Exception as e:
    print("Помилка при створенні файлу TF7_1:", e)

try:
    with open("TF7_1.txt", "r", encoding="utf-8") as file1:
        text = file1.read()

    import re

    words = re.findall(r"[А-Яа-яA-Za-zЇїІіЄє']+", text)

    doubled = [word for word in words if re.search(r"(.)\1", word)]

    with open("TF7_2.txt", "w", encoding="utf-8") as file2:
        if doubled:
            for word in doubled:
                file2.write(word + "\n")
        else:
            file2.write("Слів із подвоєнням букв не знайдено.\n")

    print("Файл TF7_2.txt створено успішно.")
except FileNotFoundError:
    print("Помилка: файл TF7_1.txt не знайдено.")
except Exception as e:
    print("Помилка при обробці файлів:", e)

try:
    with open("TF7_2.txt", "r", encoding="utf-8") as file2:
        print("\nВміст файлу TF7_2.txt:")
        for line in file2:
            print(line.strip())
except FileNotFoundError:
    print("Помилка: файл TF7_2.txt не знайдено.")
except Exception as e:
    print("Помилка при читанні файлу TF7_2:", e)
