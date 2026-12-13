import os
import matplotlib
matplotlib.use("Agg")      
import matplotlib.pyplot as plt
from nltk.corpus import inaugural, stopwords

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
os.makedirs(OUT, exist_ok=True)

# NLTK's English stopwords + speech filler that would otherwise top every ranking
STOP = set(stopwords.words("english")) | {"us", "let", "one", "must", "may", "shall",
                                          "upon", "mr", "also", "every", "make"}


def clean_words(fid, drop_stop=False):
    """Lower-cased alphabetic tokens of one inaugural speech."""
    ws = [w.lower() for w in inaugural.words(fid) if w.isalpha()]
    return [w for w in ws if w not in STOP] if drop_stop else ws


def label(fid):
    """'1961-Kennedy.txt' -> 'Kennedy 1961'"""
    year, name = fid[:-4].split("-")
    return f"{name} {year}"


def save(fig, name):
    path = os.path.join(OUT, name)
    fig.savefig(path, dpi=150, bbox_inches="tight")
    plt.close(fig)
    print("saved ->", path)
    return path
