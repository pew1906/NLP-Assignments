# Grammar in CNF form
grammar = {
    "S": [("NP", "VP")],
    "VP": [("V", "NP")],
    "NP": [("Det", "N")],
    "Det": ["the", "a"],
    "N": ["cat", "dog"],
    "V": ["chased", "saw"]
}

sentence = input("Enter a sentence: ")

words = sentence.split()
n = len(words)
print("Tokens:", words)

table = [[set() for j in range(n)] for i in range(n)]

for j in range(n):
    for lhs in grammar:
        for rule in grammar[lhs]:
            if rule == words[j]:
                table[j][j].add(lhs)

for length in range(2, n + 1):
    for i in range(n - length + 1):
        j = i + length - 1
        for k in range(i, j):
            for lhs in grammar:
                for rule in grammar[lhs]:
                    if isinstance(rule, tuple):
                        B, C = rule
                        if B in table[i][k] and C in table[k + 1][j]:
                            table[i][j].add(lhs)

if "S" in table[0][n-1]:
    print("Sentence is grammatically valid.")
else:
    print("Sentence is NOT grammatically valid.")

print("\nCYK Parsing Table:")
for row in table:
    print(row)