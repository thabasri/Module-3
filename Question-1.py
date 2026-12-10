def remove(text):
    n = int(input("Enter the index to remove: "))
    a = ""
    for i in range(len(text)):
        if i != n:
            a = a + text[i]
    return a

s = input("Enter a string: ")
print("Modified string:", remove(s))
