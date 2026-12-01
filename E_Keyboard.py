S = "qwertyuiopasdfghjkl;zxcvbnm,./"

direction = input().strip()
text = input().strip()

result = ""

for char in text:
    i = S.index(char)

    if direction == "R":
        result += S[i - 1]
    else:
        result += S[i + 1]

print(result)