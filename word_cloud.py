from nltk.probability import FreqDist
from nltk.corpus import inaugural, stopwords
from wordcloud import WordCloud
import matplotlib.pyplot as plt
import numpy as np

stop = set(stopwords.words('english'))
words = [w.lower() for w in inaugural.words('2009-Obama.txt')
         if w.isalpha() and w.lower() not in stop]
fd = FreqDist(words)

# circular mask: white (255) areas stay empty
y, x = np.ogrid[:1000, :1000]
mask = np.where((x - 500)**2 + (y - 500)**2 > 480**2, 255, 0).astype(np.uint8)

wc = WordCloud(mask=mask, background_color='#0d1117', colormap='Set2',
               max_words=200, prefer_horizontal=0.7,
               contour_width=4, contour_color='#f0a500', random_state=42)
wc.generate_from_frequencies(fd)
wc.to_file('wordcloud_obama_circle.png')

plt.figure(figsize=(8, 8))
plt.imshow(wc, interpolation='bilinear')
plt.axis('off')
plt.title('Obama 2009 Inaugural Address')
plt.show()
