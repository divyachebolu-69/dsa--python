from collections import Counter
text = "to be or not to be"
print(Counter(text.split()).most_common(2))   