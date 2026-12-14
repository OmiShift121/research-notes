# Attention, from scratch

The whole thing in one line:

    out = softmax(Q K^T / sqrt(d_k)) V

## why the sqrt
Dot products of dimension d_k have variance ~d_k. Without scaling, softmax
saturates and gradients vanish.

## shapes
- Q: (seq, d_k), K: (seq, d_k), V: (seq, d_v)
- scores: (seq, seq)
- out: (seq, d_v)

## causal mask
position i may only attend to j <= i. Add -inf to forbidden cells before
softmax so they become zero.

## multi-head
split d_model into h heads of d_head = d_model / h, run attention per head,
concatenate, project. Gives the layer h different "views" of the sequence.

## gotchas
- masks must be applied before softmax, not after
- softmax is computed per row, over keys
- causal attention is why generation is O(n) per token with a KV cache
