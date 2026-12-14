
import math

def create_chunk_embeddings(chunks, token_embeddings, attention_masks):

    results = []

    for i in range(len(chunks)):

        # Get token embeddings and attention mask for this chunk
        embeddings = token_embeddings[i]
        mask = attention_masks[i]

        # Mean pooling
        pooled = [0.0] * len(embeddings[0])
        n = 0

        for j in range(len(mask)):

            if mask[j] != 0:

                for k in range(len(pooled)):
                    pooled[k] += embeddings[j][k]

                n += 1

        if n == 0:
            continue

        # Divide by number of valid tokens
        pooled = [x / n for x in pooled]

        # L2 normalization
        norm = math.sqrt(sum(x * x for x in pooled))

        if norm != 0:
            normalized = [x / norm for x in pooled]
        else:
            normalized = pooled

        d=chunks[i].copy()
        d["embedding"]=normalized
        results.append(d)

    return results
