from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


def recommend_books(books, selected_title):

    documents = [
        f"{book[1]} {book[2]} {book[3]}"
        for book in books
    ]

    vectorizer = TfidfVectorizer()

    vectors = vectorizer.fit_transform(documents)

    selected_index = None

    for i, book in enumerate(books):
        if book[1].lower() == selected_title.lower():
            selected_index = i
            break

    if selected_index is None:
        return []

    similarity = cosine_similarity(
        vectors[selected_index],
        vectors
    )

    scores = list(
        enumerate(similarity[0])
    )

    scores.sort(
        key=lambda x: x[1],
        reverse=True
    )

    recommendations = []

    for index, score in scores[1:4]:
        recommendations.append(
            (books[index][1], score)
        )

    return recommendations


def smart_search(books, query):

    documents = [
        f"{book[1]} {book[2]} {book[3]}"
        for book in books
    ]

    vectorizer = TfidfVectorizer()

    search_docs = documents + [query]

    vectors = vectorizer.fit_transform(
        search_docs
    )

    query_vector = vectors[-1]

    book_vectors = vectors[:-1]

    similarity = cosine_similarity(
        query_vector,
        book_vectors,
    )

    best_index = similarity.argmax()

    best_score = similarity[0][best_index]

    if best_score <= 0:
        return None

    return books[best_index]