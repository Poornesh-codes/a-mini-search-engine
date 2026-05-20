# Vector Space Search Engine in Python

A simple search engine built using Python and cosine similarity.

This project converts documents into vectors using word frequencies and compares them with a search query to find similar documents.

---

## Features

- Document vectorization
- Cosine similarity search
- Text preprocessing
- Ranked search results
- Stop-word filtering
- Basic search engine indexing

---

## How It Works

1. Documents are converted into word-frequency dictionaries.
2. The query is also converted into a vector.
3. Cosine similarity is calculated between the query and each document.
4. Results are ranked based on similarity score.

---

## Cosine Similarity Formula

```text
cos(θ) = (A · B) / (|A| |B|)
```

Where:

- `A · B` = dot product
- `|A|` and `|B|` = vector magnitudes

---

## Example

Search:

```text
machine learning
```

Output:

```text
0.4999999999999999 -> Machine learning enables computers to learn from data
0.24999999999999994 -> Deep learning uses neural networks with many layers
```

---

## Run the Project

```bash
python main.py
```

---

## Concepts Used

- Vector Space Model
- Cosine Similarity
- Information Retrieval
- Text Processing
- Search Ranking

---

## Future Improvements

- TF-IDF
- Stemming
- Inverted Index
- Fuzzy Search
- Semantic Search