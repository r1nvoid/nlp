from nltk.probability import FreqDist
from nltk.corpus import inaugural

words = [w.lower() for w in inaugural.words('2009-Obama.txt') if w.isalpha()]
big = [w for w in words if len(w) >= 8]

print("Most common high-sounding words:")
print(FreqDist(big).most_common(15))

print("\nAll unique high-sounding words (longest first):")
print(sorted(set(big), key=len, reverse=True))

# Rare ones (used only once)
fd = FreqDist(words)
print("\nUsed only once:", [w for w in fd.hapaxes() if len(w) >= 8])