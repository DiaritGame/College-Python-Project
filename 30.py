def analyze_file(filename):
    d = {}
    with open(filename, "r", encoding="utf-8") as file:
        text_lines = file.readlines()

        count_lines = 0
        max_line = ''
        uniqe_words = set()
        count_words = 0

        for line in text_lines:
            count_lines += 1

            if len(line) > len(max_line):
                max_line = line

            for word in line.split():
                uniqe_words.add(word)

                count_words += 1


        result = {"Количество строк": count_lines,
                 "Самая длинная строка": max_line.split('\n'),
                 "Уникальные слова": uniqe_words,
                 "Количество слов": count_words}
        for k, v in result.items():
            print(f'{k}: {v}')
print(analyze_file("data/article.txt"))
