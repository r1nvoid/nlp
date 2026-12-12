from nltk.corpus import inaugural

for fid in ['2009-Obama.txt', '2013-Obama.txt']:
    words = [w.lower() for w in inaugural.words(fid) if w.isalpha()]
    big = [w for w in words if len(w) >= 8]

    pct_tokens = len(big) / len(words) * 100
    pct_unique = len(set(big)) / len(set(words)) * 100

    print(fid)
    print(f"  total words: {len(words)}, high-sounding: {len(big)}")
    print(f"  % of all words:    {pct_tokens:.2f}%")
    print(f"  % of unique words: {pct_unique:.2f}%")

words = [w.lower() for w in inaugural.words('2009-Obama.txt') if w.isalpha()]
print("\nThreshold comparison (2009):")
for n in [6, 7, 8, 9, 10]:
    pct = sum(1 for w in words if len(w) >= n) / len(words) * 100
    print(f"  {n}+ letters: {pct:.2f}%")