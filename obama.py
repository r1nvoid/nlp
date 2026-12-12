from nltk.probability import FreqDist
from nltk.corpus import inaugural, stopwords

stop = set(stopwords.words('english'))

def top_words(fid, n=5):
    words = [w.lower() for w in inaugural.words(fid) if w.isalpha() and w.lower() not in stop]
    return FreqDist(words).most_common(n)

t1 = top_words('2009-Obama.txt')
t2 = top_words('2013-Obama.txt')

print("First term (2009): ", t1)
print("Second term (2013):", t2)

# Side by side
print(f"\n{'2009':<20}{'2013'}")
for a, b in zip(t1, t2):
    print(f"{a[0] + ' ' + str(a[1]):<20}{b[0] + ' ' + str(b[1])}")