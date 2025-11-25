while True:
    print("Привет, я уже вижу тебя!")
    my_first_testing_name = input("Давай знакомиться_напиши здесь своё имя: .... ")

    if my_first_testing_name.strip() == "":
        print("Ты не написал своё имя!")
        print("Если хочешь попробовать снова - просто напиши имя")
        print("Если хочешь выйти - нажми Ctrl+C")
        print("Чтобы перезапустить программу - закрой это окно и запусти снова")
        print()
    else:
        # Делаем первую букву имени заглавной
        my_first_testing_name = my_first_testing_name.strip().capitalize()
        
        print("  ╭─────╮  ")
        print("  │ • • │  ")
        print("  │  ▽  │  ")
        print("  ╰─────╯  ")
        print(my_first_testing_name + ", очень приятно ! Рад знакомству!")
        print()
        print("Если всё верно - нажми Enter для выхода")
        print("Если имя не то - закрой программу и перезапусти файл снова")
        print("Или нажми Ctrl+C для выхода и запусти программу заново")
        input()
        break
    