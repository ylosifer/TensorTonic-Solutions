
import math

def retrieve_top_k(query_embedding, chunks, k):
    """
    Returns: ranked copies of the k most similar chunk records with scores
    """

    q = 0
    for i in query_embedding:
        q += i ** 2
    q = math.sqrt(q)

    temp = []

    for chunk in chunks:
        c = 0
        score = 0

        for j in range(len(chunk["embedding"])):
            value = chunk["embedding"][j]

            c += value ** 2
            score += query_embedding[j] * value

        c = math.sqrt(c)

        if c == 0 or q == 0:
            score = 0
        else:
            score = score / (c * q)

        # Create a copy instead of modifying original chunk
        record = chunk.copy()
        record["score"] = score

        temp.append(record)

    # Sort in descending order of similarity
    temp = sorted(temp, key=lambda x: x["score"], reverse=True)

    return temp[:k]
