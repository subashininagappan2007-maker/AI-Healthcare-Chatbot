while True:

    question = input("\nAsk: ")

    if question.lower() == "exit":
        break

    if question.lower() == "summary":
        print(bot.summarize_report())
        continue

    mode = input("Mode (normal/kid): ")

    language = input("Language: ")

    answer = bot.chat(question, mode, language)

    print(answer)