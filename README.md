# Text-Summarization-using-NLP

# 🧠 Text Summarization using NLP

A simple and interactive **web application** built using **Flask and Natural Language Processing (NLP)** that generates concise summaries from long pieces of text.

This project uses **NLTK (Natural Language Toolkit)** to process text, remove stopwords, calculate word frequencies, and extract the most important sentences.

---

## 🚀 Features

* 📄 Extractive Text Summarization
* 🔍 Removes stopwords and punctuation
* 📊 Word frequency-based sentence scoring
* ⚡ Fast and lightweight Flask web app
* 💻 User-friendly interface
* 🧠 Uses NLP techniques with NLTK

---

## 🛠️ Technologies Used

* Python
* Flask
* NLTK
* HTML
* CSS

---

## 📁 Project Structure

```
Text-Summarization-Using-NLP/
│
├── app.py
├── requirements.txt
├── README.md
│
├── templates/
│   ├── index.html
│   └── summary.html
│
└── static/
    └── style.css
```

---

## ⚙️ Setup Instructions

### 1️⃣ Clone the Repository

```
git clone https://github.com/yourusername/Text-Summarization-Using-NLP.git
cd Text-Summarization-Using-NLP
```

---

### 2️⃣ Install Dependencies

```
pip install -r requirements.txt
```

---

### 3️⃣ Download NLTK Resources

Run Python and execute:

```
import nltk
nltk.download('punkt')
nltk.download('punkt_tab')
nltk.download('stopwords')
```

---

### 4️⃣ Create Project Folders

Make sure your project has the following folders:

**templates folder**

Create a folder named `templates` and place:

* `index.html`
* `summary.html`

inside it.

**static folder**

Create a folder named `static` and place:

* `style.css`

inside it.

---

### 5️⃣ Run the Application

```
python app.py
```

---

### 6️⃣ Open in Browser

```
http://127.0.0.1:5000
```

---

## 🧠 How It Works

1. User enters text in the input box
2. Text is cleaned (removes punctuation & stopwords)
3. Word frequencies are calculated
4. Sentences are scored based on important words
5. Top sentences are selected
6. Summary is displayed

---

## 📌 Future Improvements

* 📂 Upload text/PDF/DOCX files
* 📊 Show word count and summary percentage
* 📋 Copy summary button
* 🎨 Improve UI with Bootstrap
* ☁️ Deploy on Render / Railway

---

## 🙌 Acknowledgements

* NLTK Library for NLP processing
* Flask for web framework

