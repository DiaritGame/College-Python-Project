def analyze_file(filename):
    d = {}
    with open(filename, "r", encoding="utf-8") as file:
        text_lines = file.readlines()

        count_lines = 0
        max_line = ''
        uniqe_words = []
        count_words = 0

        for line in text_lines:
            count_lines += 1

            if len(line) > len(max_line):
                max_line = line

            for word in line.split(' '):
                if word not in uniqe_words:
                    uniqe_words.append(word)

                count_words += 1


        otvet = {1: count_lines, 2: max_line.split('\n'), 3: uniqe_words, 4: count_words}
        for k, v in otvet.items():
            print(f'{k}: {v}')
print(analyze_file("data/article.txt"))