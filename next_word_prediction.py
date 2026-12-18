sentences = [
    "I love Python",
    "I love Java",
    "I like Python",
    "I like coding"
]

word = input("Enter a word: ").lower()

found = []

for s in sentences:
    words = s.lower().split()

    for i in range(len(words)-1):
        if words[i] == word:
            found.append(words[i+1])

if found:
    print("Next word predictions:", found)
else:
    print("No prediction found")
