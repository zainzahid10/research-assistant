from fastembed import TextEmbedding

model = TextEmbedding('BAAI/bge-small-en-v1.5')

def make_chunks(text, size = 800, overlap = 100):
    chunks = []
    start = 0
    while start < len(text):
        chunks.append(text[start:start + size])
        start += size - overlap

    return chunks

def best_chunks(text, query, top = 4):
    chunks = make_chunks(text)
    vectors = list(model.embed(chunks))
    query_vector = list(model.embed([query]))[0]

    scores = [query_vector @ v for v in vectors]
    ranking = sorted(range(len(chunks)), key = lambda i: scores[i], reverse = True)

    print("Kul tukre:", len(chunks), "| Chune gaye:", ranking[:top])

    return "\n...\n".join(chunks[i] for i in ranking[:top])
