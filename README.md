# AI Virtual Library

## Overview

AI Virtual Library is a Python-based desktop application that allows users to manage their personal book collection, track reading progress, receive book recommendations, and perform intelligent book searches using Natural Language Processing techniques.

The application uses Tkinter for the graphical user interface, SQLite for data storage, and Scikit-learn for implementing recommendation and search functionality.

---

## Features

### Library Management

* Add new books to the library
* View all stored books
* Delete books from the library

### Reading Progress Tracking

* Update current reading progress
* Track pages read per day
* Visual progress bar showing completion percentage
* Estimated completion date prediction

### AI-Powered Features

* Book recommendation system using TF-IDF Vectorization and Cosine Similarity
* Smart search based on book descriptions, genres, titles, and authors

---

## Technologies Used

* Python
* Tkinter
* SQLite
* Scikit-learn

---

## Project Structure

```text
VirtualLibrary/
│
├── gui.py
├── database.py
├── recommendation.py
├── main.py
├── library.db
├── requirements.txt
└── README.md
```

---

## Installation

Clone the repository:

```bash
git clone <repository-url>
cd VirtualLibrary
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

## Running the Application

```bash
python main.py
```

---

## Database Schema

### Books Table

| Column        | Type    |
| ------------- | ------- |
| id            | INTEGER |
| title         | TEXT    |
| author        | TEXT    |
| genre         | TEXT    |
| pages         | INTEGER |
| current_page  | INTEGER |
| pages_per_day | INTEGER |

---

## AI Recommendation System

The recommendation engine uses:

* TF-IDF Vectorization
* Cosine Similarity

Books with similar metadata are recommended to the user.

---

## Smart Search

Users can enter keywords or genre-related queries. The application identifies the most relevant book using text similarity techniques.

Example:

```text
fantasy wizard magic
romance love
mystery detective
```

---

## Sample Data Included

The repository contains sample books to demonstrate:

* Recommendations
* Smart Search
* Progress Tracking

---

## Author

Deepanshi Sharma
