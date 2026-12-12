# NLP Frequency Analysis

A small collection of Python scripts for exploring word frequencies in the NLTK Brown Corpus and inaugural addresses. The examples include conditional frequency distributions, comparisons of Barack Obama's 2009 and 2013 inaugural addresses, and a circular word cloud.

## Requirements

- Python 3.9 or newer
- The Python packages listed in `requirements.txt`
- NLTK corpora used by the examples (downloaded in the setup step)

## Setup

From this directory, create and activate a virtual environment, then install the dependencies:

```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Download the NLTK data required by the scripts:

```powershell
python installation.py
```

## Scripts

- `brown_corpus.py` prints examples and summary statistics from Brown Corpus genres.
- `inaugural.py` explores speech files and word counts in the inaugural corpus.
- `conditional_frequency.py` compares word frequencies across genres and Obama speeches.
- `high_sounding_frequency.py` lists longer words from Obama's 2009 speech.
- `high_sounding_percentage.py` compares the proportion of longer words in two speeches.
- `obama.py` compares common non-stopwords in the 2009 and 2013 speeches.
- `word_cloud.py` displays a word cloud and saves `wordcloud_obama_circle.png` in the current directory.

Run a script from this directory, for example:

```powershell
python brown_corpus.py
```

The first run may take a moment while NLTK loads its downloaded corpora. `word_cloud.py` opens a Matplotlib window in addition to writing its PNG output.