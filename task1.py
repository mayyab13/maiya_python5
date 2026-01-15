import string

with open("text.txt", "r", encoding="utf-8") as file:
    lines = file.readlines()

line_count = len(lines)
words = []
word_count = {}

for line in lines:
    line = line.lower()
    line = line.translate(str.maketrans("", "", string.punctuation))
    words += line.split()

for word in words:
    if word in word_count:
        word_count[word] += 1
    else:
        word_count[word] = 1

with open("analysis.txt", "w", encoding="utf-8") as file:
    file.write("Lines: " + str(line_count) + "\n")
    file.write("Words: " + str(len(words)) + "\n")
    file.write("Word frequency:\n")
    for word in word_count:
        file.write(word + ": " + str(word_count[word]) + "\n")
