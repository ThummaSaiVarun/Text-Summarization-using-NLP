from flask import Flask, render_template, request
import nltk
import string
from heapq import nlargest
from nltk.corpus import stopwords
from nltk.tokenize import sent_tokenize, word_tokenize

# Download required datasets (only first time)
nltk.download('punkt_tab')
nltk.download('stopwords')

app = Flask(__name__)

stop_words = set(stopwords.words("english"))


def generate_summary(text):

    if not text.strip():
        return "Please enter some text."

    # Remove punctuation
    cleaned_text = "".join(
        [char for char in text if char not in string.punctuation]
    )

    words = cleaned_text.split()

    processed_words = [
        word.lower()
        for word in words
        if word.lower() not in stop_words
    ]

    if len(processed_words) == 0:
        return "Unable to generate summary."

    # Word Frequency
    word_freq = {}

    for word in processed_words:
        word_freq[word] = word_freq.get(word, 0) + 1

    max_freq = max(word_freq.values())

    for word in word_freq:
        word_freq[word] /= max_freq

    # Sentence Tokenization
    sentences = sent_tokenize(text)

    sentence_scores = {}

    for sentence in sentences:
        for word in word_tokenize(sentence.lower()):
            if word in word_freq:
                sentence_scores[sentence] = sentence_scores.get(sentence, 0) + word_freq[word]

    if len(sentences) <= 3:
        summary_length = 1
    else:
        summary_length = max(1, len(sentences) // 3)

    summary_sentences = nlargest(
        summary_length,
        sentence_scores,
        key=sentence_scores.get
    )

    summary = " ".join(summary_sentences)

    return summary


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/summary", methods=["POST"])
def summary():

    text = request.form["text"]

    result = generate_summary(text)

    return render_template(
        "summary.html",
        original=text,
        summary=result
    )


if __name__ == "__main__":
    app.run(debug=True)