
# Day 16 - Introduction to Transformers and Self-Attention

import numpy as np
import matplotlib.pyplot as plt

# 1. Sample sentence
tokens = ["The", "cat", "sat", "on", "mat"]

print("Input Tokens:")
print(tokens)

# 2. Create simple token embeddings
# Each token is represented by a vector of 4 numbers.
np.random.seed(42)

embedding_dim = 4
sequence_length = len(tokens)

embeddings = np.random.rand(sequence_length, embedding_dim)

print("\nToken Embeddings:")
print(embeddings.round(3))

# 3. Positional Encoding
# Gives the model information about token positions.

def positional_encoding(seq_len, d_model):

    position = np.arange(seq_len)[:, np.newaxis]

    dimensions = np.arange(d_model)[np.newaxis, :]

    angles = position / np.power(
        10000,
        (2 * (dimensions // 2)) / d_model
    )

    encoding = np.zeros((seq_len, d_model))

    encoding[:, 0::2] = np.sin(angles[:, 0::2])
    encoding[:, 1::2] = np.cos(angles[:, 1::2])

    return encoding


position_info = positional_encoding(
    sequence_length,
    embedding_dim
)

# Add positional information to token embeddings
input_vectors = embeddings + position_info

print("\nEmbeddings with Positional Encoding:")
print(input_vectors.round(3))

# 4. Initialize Query, Key and Value weight matrices

Wq = np.random.rand(embedding_dim, embedding_dim)
Wk = np.random.rand(embedding_dim, embedding_dim)
Wv = np.random.rand(embedding_dim, embedding_dim)

# 5. Calculate Query, Key and Value

Q = np.dot(input_vectors, Wq)
K = np.dot(input_vectors, Wk)
V = np.dot(input_vectors, Wv)

print("\nQuery (Q):")
print(Q.round(3))

print("\nKey (K):")
print(K.round(3))

print("\nValue (V):")
print(V.round(3))

# 6. Calculate Scaled Dot-Product Attention

def softmax(x):
    exp_values = np.exp(x - np.max(x, axis=-1, keepdims=True))
    return exp_values / np.sum(
        exp_values,
        axis=-1,
        keepdims=True
    )


# Calculate attention scores
scores = np.dot(Q, K.T) / np.sqrt(embedding_dim)

# Convert scores into attention probabilities
attention_weights = softmax(scores)

# Calculate final attention output
attention_output = np.dot(attention_weights, V)

print("\nAttention Weights:")
print(attention_weights.round(3))

print("\nAttention Output:")
print(attention_output.round(3))

# 7. Visualize attention weights

plt.figure(figsize=(8, 6))

plt.imshow(
    attention_weights,
    cmap="Blues",
    vmin=0,
    vmax=1
)

plt.colorbar(label="Attention Weight")

plt.xticks(
    range(sequence_length),
    tokens
)

plt.yticks(
    range(sequence_length),
    tokens
)

plt.xlabel("Key Tokens")
plt.ylabel("Query Tokens")
plt.title("Self-Attention Weight Matrix")

# Display values inside the heatmap
for i in range(sequence_length):
    for j in range(sequence_length):
        plt.text(
            j,
            i,
            f"{attention_weights[i, j]:.2f}",
            ha="center",
            va="center"
        )

plt.tight_layout()
plt.show()
