
# Day 10 – Unsupervised Learning and K-Means Clustering

## Topics Covered

- Introduction to Unsupervised Learning
- Supervised vs Unsupervised Learning
- Clustering
- K-Means Clustering Algorithm
- Centroids
- Euclidean Distance
- Cluster Assignment
- Feature Scaling
- Inertia
- Silhouette Score

## 1. What is Unsupervised Learning?

Unsupervised Learning is a type of Machine Learning
where a model learns patterns and structures from
unlabelled data.

Unlike supervised learning, the dataset does not
contain target labels for the model to learn from.

## 2. What is Clustering?

Clustering is an unsupervised learning technique
that groups similar data points together.

Data points within the same cluster are generally
more similar to each other than to points in other clusters.

Applications:
- Customer segmentation
- Grouping similar documents
- Image segmentation
- Identifying patterns in data

## 3. K-Means Clustering

K-Means is an unsupervised Machine Learning algorithm
that divides data into K clusters.

It assigns each data point to the nearest cluster
based on distance from the cluster centroids.

## 4. How K-Means Works

1. Choose the number of clusters (K).
2. Initialize K centroids.
3. Calculate the distance from each data point
   to the centroids.
4. Assign each point to its nearest centroid.
5. Recalculate the centroids using the assigned points.
6. Repeat until the assignments or centroids stop changing
   significantly.

## 5. Important Concepts

### Centroid
The center of a cluster, calculated using the mean
of the points assigned to that cluster.

### Euclidean Distance
Measures the straight-line distance between two points.

### Inertia
Measures the sum of squared distances between data points
and their assigned cluster centroids.

Lower inertia means points are closer to their centroids,
but it generally decreases as K increases.

### Silhouette Score
Measures how well each data point fits within its own
cluster compared with other clusters.

Its value ranges from -1 to +1.
A higher score generally indicates better-separated clusters.

## 6. Why Feature Scaling?

K-Means uses distance calculations.

Features with larger numerical ranges can dominate
the distance calculations.

StandardScaler helps bring features to comparable scales.

## 7. Practical Implementation

Generated sample data using Scikit-learn's make_blobs()
function and applied K-Means clustering.

### Workflow

1. Generate sample data.
2. Scale the features.
3. Create a K-Means model.
4. Set the number of clusters to 3.
5. Fit the model and assign cluster labels.
6. Calculate inertia and silhouette score.
7. Visualize clusters and centroids.

## Key Takeaways

- Unsupervised Learning works with unlabelled data.
- Clustering groups similar data points.
- K-Means uses centroids to form clusters.
- The value of K determines the number of clusters.
- Feature scaling is important for distance-based algorithms.
- Inertia and silhouette score help evaluate clustering.

## Tools & Libraries

- Python
- NumPy
- Matplotlib
- Scikit-learn
