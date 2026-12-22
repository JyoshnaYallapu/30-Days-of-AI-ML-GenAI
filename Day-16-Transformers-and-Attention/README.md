
# Day 16 – Introduction to Transformers and Attention

## Topics Covered

- Introduction to Transformers
- Transformer Architecture
- Attention Mechanism
- Self-Attention
- Query, Key and Value
- Scaled Dot-Product Attention
- Token Embeddings
- Positional Encoding
- Multi-Head Attention
- Encoder and Decoder
- Attention Weight Matrix

## 1. What is a Transformer?

A Transformer is a neural network architecture
introduced for processing sequential data.

It uses attention mechanisms to understand
relationships between different tokens in a sequence.

Transformers are widely used in:

- ChatGPT and other language models
- Text Generation
- Machine Translation
- Text Summarization
- Question Answering
- Image Processing

## 2. What is Attention?

Attention is a mechanism that allows a model
to focus on relevant information in an input sequence.

Instead of treating every word independently,
the model calculates how much attention each token
should give to other tokens.

Example:

"The animal didn't cross the road because it was tired."

Attention can help a model connect the word "it"
with the relevant word "animal".

## 3. What is Self-Attention?

Self-Attention allows each token in a sequence
to consider information from other tokens
in the same sequence.

It helps the model capture relationships
between words, even when they are far apart.

## 4. Query, Key and Value

Self-Attention uses three important representations:

### Query (Q)
Represents what information a token is looking for.

### Key (K)
Represents the information available for matching.

### Value (V)
Contains the information that contributes
to the final attention output.

These are calculated from input representations
using learned weight matrices.

## 5. Scaled Dot-Product Attention

The attention mechanism calculates similarities
between Query and Key vectors.

Formula:

Attention(Q, K, V) =
Softmax(QK^T / sqrt(d_k)) V

Where:

- Q = Query matrix
- K = Key matrix
- V = Value matrix
- K^T = Transpose of Key matrix
- d_k = Dimension of Key vectors
- Softmax = Converts scores into probabilities

The resulting attention weights determine
how Value vectors are combined.

## 6. Positional Encoding

Transformers do not inherently process tokens
in sequential order like traditional recurrent networks.

Positional Encoding adds information about
the position of each token in a sequence.

It helps the model distinguish different
word positions.

## 7. Multi-Head Attention

Multi-Head Attention uses multiple attention
heads to learn different relationships
between tokens at the same time.

Each head calculates attention independently.

Their outputs are combined to create
a richer representation.

## 8. Transformer Architecture

The original Transformer architecture contains:

### Encoder

- Multi-Head Self-Attention
- Feed-Forward Neural Network
- Residual Connections
- Layer Normalization

The encoder processes the input sequence
and creates contextual representations.

### Decoder

- Masked Multi-Head Self-Attention
- Encoder-Decoder Attention
- Feed-Forward Neural Network
- Residual Connections
- Layer Normalization

The decoder generates output sequences
using previously generated tokens and encoder information.

Modern Transformer models can use different
architectures:

- Encoder-only: BERT
- Decoder-only: GPT
- Encoder-Decoder: T5

## 9. Practical Implementation

Implemented a basic Scaled Dot-Product
Self-Attention mechanism using NumPy.

### Workflow

1. Create sample input tokens.
2. Represent tokens using numerical embeddings.
3. Add positional encoding.
4. Calculate Query, Key and Value matrices.
5. Calculate attention scores.
6. Apply Softmax to obtain attention weights.
7. Calculate the attention output.
8. Visualize attention weights using a heatmap.

## 10. Important Concepts

- Embeddings: Numerical representations of tokens.
- Query: Information a token is looking for.
- Key: Information used for matching.
- Value: Information combined in the output.
- Softmax: Converts scores into probabilities.
- Positional Encoding: Adds token-position information.
- Multi-Head Attention: Learns different relationships
  through multiple attention heads.

## Key Takeaways

- Transformers use attention to process relationships
  between tokens.
- Self-Attention allows tokens to consider other tokens.
- Query, Key and Value are essential to attention.
- Positional Encoding provides information about token order.
- Multi-Head Attention captures different relationships.
- The original Transformer contains encoder and decoder components.

## Tools & Libraries

- Python
- NumPy
- Matplotlib
