alphabet = ['А', 'Б', 'В', 'Г', 'Ґ', 'Д', 'Е', 'Є', 'Ж', 'З', 'И', 'І', 'Ї', 'Й', 'К', 'Л', 'М', 'Н', 'О', 'П', 'Р', 'С', 'Т', 'У', 'Ф', 'Х', 'Ц', 'Ч', 'Ш', 'Щ', 'Ь', 'Ю', 'Я']
k = 3
word = "КИЇВ"
answer = ""

for l in word:
    answer += getNextLetter(l)

def getNextLetter(char):
    for i in range(len(alphabet)):
        if alphabet[i] == char:
            return alphabet[(i+3)%33]

print(answer)