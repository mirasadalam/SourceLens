# SourceLens

Search a fictional help center using BM25. The index splits Markdown on blank lines, counts document frequencies across passages and ranks up to three excerpts with filename and paragraph number. This demonstrates the retrieval stage of a RAG system. All displayed text comes directly from the files.

Try `python model.py "file upload limits"` or search for “superconductivity” to see a no-match result. Add UTF-8 Markdown files under docs and restart to rebuild the index. Paragraph numbers change when blocks move.

The ranker uses k1 = 1.5 and b = 0.75. Scores are relative, not probabilities. A single shared word can produce a weak result. Synonyms without lexical overlap are missed. Tests check four sample top results, result limits and an unrelated query.

## Browser demo on port 8042

From the extracted project directory with Python 3.10 or newer, run

```sh
python -m unittest -v
python app.py
```

Open the localhost URL printed in the terminal. Stop with Ctrl+C. No packages or keys required. Use sample queries only because browser history and local request logs can retain query text.
