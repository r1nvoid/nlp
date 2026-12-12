from nltk.corpus import brown

print("Categories:", brown.categories())
print("Total words:", len(brown.words()))
print("First 20 words:", brown.words()[:20])
print("First sentence:", brown.sents()[0])
print("News words:", brown.words(categories='news')[:20])
print("Romance sentences:", brown.sents(categories='romance')[:2])
print("Tagged words (news):", brown.tagged_words(categories='news')[:10])
print("File IDs:", brown.fileids()[:5])

for genre in ['news', 'romance', 'humor']:
    words = brown.words(categories=genre)
    print(genre, "-> total:", len(words), "unique:", len(set(words)))