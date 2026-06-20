# Lingo

Lingo is a web-based language learning platform built with Django. The application helps users expand their English vocabulary using flashcards, a built-in dictionary, and a spaced repetition system designed to improve long-term retention.

## Features

### Flashcard Management

* Create personal flashcards
* Edit and delete flashcards
* Store private flashcards linked to a user account
* Organize public flashcards into language-level decks (A1–C2)

### Spaced Repetition Learning

* Adaptive review scheduling
* Increasing review intervals after correct answers
* Progress reset after incorrect answers
* Card learning states:

  * New
  * Learning
  * Review
  * Mastered

### Dictionary

* English → Polish translation
* Synonym lookup
* Antonym lookup
* Powered by WordNet and Google Translator

### Statistics Dashboard

Track learning progress through:

* Total flashcards created
* Total reviews completed
* Correct answers
* Incorrect answers
* Accuracy percentage
* Current study session duration
* Total accumulated study time

### Administrator Features

Administrators can:

* Manage public decks
* Create public flashcards
* Edit flashcard content directly from the application
* Delete any flashcard
* View statistics for all registered users

# Technology Stack

## Backend

* Python
* Django

## Database

* SQLite

## Frontend

* HTML
* CSS

## External Libraries

* deep-translator
* nltk

# Project Structure

```text
Lingo/
│
├── manage.py
├── requirements.txt
├── db.sqlite3
│
├── Lingo/
│   ├── settings.py
│   ├── urls.py
│   ├── wsgi.py
│   └── asgi.py
│
├── LINGU/
│   ├── models.py
│   ├── views.py
│   ├── forms.py
│   ├── urls.py
│   ├── tests.py
│   ├── admin.py
│   └── templates/
│
└── static/
```

---

# Installation

## Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/Lingo.git
cd Lingo
```

## Create a virtual environment

### Windows

```bash
python -m venv venv
venv\Scripts\activate
```

### Linux / macOS

```bash
python3 -m venv venv
source venv/bin/activate
```

## Install dependencies

```bash
pip install -r requirements.txt
```

## Download WordNet data

```python
import nltk
nltk.download('wordnet')
```

---

# Database Setup

Apply migrations:

```bash
python manage.py makemigrations
python manage.py migrate
```

Create an administrator account:

```bash
python manage.py createsuperuser
```

---

# Running the Application

Start the development server:

```bash
python manage.py runserver
```

The application will be available at:

```text
http://127.0.0.1:8000/
```

---

# Testing

Run the test suite with:

```bash
python manage.py test
```

---

# Learning Algorithm

Lingo uses a simplified spaced repetition system.

After a correct answer:

* repetition count increases,
* review interval increases,
* card progresses through learning stages.

After an incorrect answer:

* repetition progress is reset,
* review interval returns to the minimum value,
* the card is scheduled for an earlier review.

This approach allows users to focus more frequently on difficult vocabulary while gradually reducing repetition of mastered words.

# Author

Developed as a Django-based educational project focused on vocabulary acquisition and long-term language retention through spaced repetition techniques.
