from nltk.probability import ConditionalFreqDist
from nltk.corpus import brown, inaugural

cfd = ConditionalFreqDist(
    (genre, word.lower())
    for genre in ['news', 'romance', 'humor']
    for word in brown.words(categories=genre)
    if word.isalpha()
)

print(cfd.conditions())
print(cfd['news'].most_common(5))
print(cfd['romance']['love'])
cfd.tabulate(conditions=['news', 'romance', 'humor'],
             samples=['the', 'love', 'money', 'said'])

cfd2 = ConditionalFreqDist(
    (fid[:4], w.lower())
    for fid in ['2009-Obama.txt', '2013-Obama.txt']
    for w in inaugural.words(fid)
    if w.isalpha()
)

print(cfd2['2009'].most_common(5))
print(cfd2['2013'].most_common(5))
cfd2.tabulate(samples=['america', 'people', 'nation', 'work', 'new'])