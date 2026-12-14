import math


def softmax(xs):
    m = max(xs)
    es = [math.exp(x - m) for x in xs]
    s = sum(es)
    return [e / s for e in es]


def attention(q, keys, values):
    # toy version: q is a vector, keys/values are lists of vectors
    d_k = len(q)
    scores = [sum(a * b for a, b in zip(q, k)) / math.sqrt(d_k) for k in keys]
    weights = softmax(scores)
    return [sum(w * v for w, v in zip(weights, vs)) for vs in zip(*values)]


if __name__ == "__main__":
    query = [1.0, 0.0]
    keys = [[1.0, 0.0], [0.0, 1.0], [0.7, 0.7]]
    values = [[1.0, 0.0, 0.0], [0.0, 1.0, 0.0], [0.5, 0.5, 0.0]]
    print(attention(query, keys, values))
