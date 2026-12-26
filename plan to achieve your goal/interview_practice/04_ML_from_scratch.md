# NumPy and machine learning from scratch

36 questions: 9 easy, 20 medium, 7 hard. 23 are marked **Must do**, so start with those.

Coding only, no theory questions. Write each one in a notebook with NumPy or pandas, then compare it with the answer.

**How to use this file**

1. Do the NumPy drills first. The models are built from them.
2. Write each exercise from a blank page. Then run it on made-up data and compare with scikit-learn.
3. Say the points under "They will check" aloud while you code. That is where marks are lost.
4. Tick it in the [tracker](tracker.html). Do the must-do models again after one week and after three weeks.

**About the answers:** each was run and compared with scikit-learn, SciPy or a known result. All of them assume `import numpy as np`. There is no PyTorch exercise here. If a job asks for deep learning, practise a plain PyTorch training loop as well.

**Reported** means a candidate report or a question site says the company asked it, with the source linked. 28 questions have that. The other 8 are ones I added to cover the topic, or that a question site lists without a company. Reports are not confirmed by the companies.

## Topics

| Topic | Questions | Must do | Levels |
| --- | --- | --- | --- |
| [NumPy drills](#numpy-drills) | 7 | 5 | 3 easy, 3 medium, 1 hard |
| [Data preparation and evaluation](#data-preparation-and-evaluation) | 6 | 5 | 2 easy, 4 medium |
| [Regression and classification models](#regression-and-classification-models) | 9 | 4 | 2 easy, 4 medium, 3 hard |
| [Clustering and dimension reduction](#clustering-and-dimension-reduction) | 2 | 2 | 2 medium |
| [Sampling and probability in code](#sampling-and-probability-in-code) | 6 | 2 | 1 easy, 5 medium |
| [Text and neural networks](#text-and-neural-networks) | 4 | 4 | 1 easy, 1 medium, 2 hard |
| [End-to-end rounds on a small dataset](#end-to-end-rounds-on-a-small-dataset) | 2 | 1 | 1 medium, 1 hard |

## NumPy drills

Short tasks, no loops allowed. These are also the building blocks of every model below.

<a id="np-standardise"></a>

### 1. Standardise columns

Easy · **Must do** · All companies · Use NumPy

Write `standardise(X)`: subtract each column's mean and divide by its standard deviation.

<details><summary>Hint and what they will check</summary>

axis=0 works down the columns. A constant column has a standard deviation of 0, so divide by 1 there.

**They will check:** Constant columns. Fit on training data only and reuse the same mean and deviation on test data.

</details>

<details><summary>Answer</summary>

```python
def standardise(X):
    mean, std = X.mean(axis=0), X.std(axis=0)
    std = np.where(std == 0, 1, std)
    return (X - mean) / std, mean, std
```

</details>

<a id="np-binomial-normalise"></a>

### 2. Random matrix with columns that sum to 1

Easy · **Must do** · Product companies and startups · Use NumPy

Draw a 100 x 100 matrix of Binomial(10, 0.3) numbers with a fixed seed. Scale every column to sum to 1.

Reported: [Google, data scientist, technical screen](https://prachub.com/coding-questions/generate-binomial-matrix-and-column-normalize).

<details><summary>Hint and what they will check</summary>

Sum down each column and let broadcasting divide. Decide out loud what an all-zero column becomes.

**They will check:** Fixed seed, no loops, an all-zero column, and a check with np.allclose instead of ==.

</details>

<details><summary>Answer</summary>

```python
def normalise_columns(M):
    total = M.sum(axis=0, keepdims=True)
    return np.divide(M, total, out=np.zeros(M.shape), where=total != 0)


matrix = np.random.default_rng(0).binomial(10, 0.3, size=(100, 100))
scaled = normalise_columns(matrix)
```

</details>

<a id="np-moving-average"></a>

### 3. Moving average without a loop

Easy · **Must do** · All companies · Use NumPy

Write `moving_average(x, k)`. Early positions average what exists so far.

Reported: [Amazon, data scientist, 7-day average as a plain Python task](https://prachub.com/coding-questions/calculate-7-day-rolling-average-for-energy-consumption).

<details><summary>Hint and what they will check</summary>

Running totals: a window sum is one total minus an earlier total.

**They will check:** The first k - 1 positions, and an empty input.

</details>

<details><summary>Answer</summary>

```python
def moving_average(x, k):
    x = np.asarray(x, dtype=float)
    total = np.concatenate([[0.0], np.cumsum(x)])
    end = np.arange(1, len(x) + 1)
    start = np.maximum(end - k, 0)
    return (total[end] - total[start]) / (end - start)
```

</details>

<a id="np-group-mean"></a>

### 4. Group averages without pandas

Medium · Product companies and startups · Use NumPy

Write `group_mean(keys, values)`.

<details><summary>Hint and what they will check</summary>

np.unique can return a group number for every row. np.bincount with weights then adds up per group.

**They will check:** The order of the groups, and text keys.

</details>

<details><summary>Answer</summary>

```python
def group_mean(keys, values):
    names, group = np.unique(keys, return_inverse=True)
    return names, np.bincount(group, weights=values) / np.bincount(group)
```

</details>

<a id="np-pairwise"></a>

### 5. Distances and cosine similarity between all pairs

Medium · **Must do** · All companies · Use NumPy

Given X (n x d) and Y (m x d), return the n x m distance matrix and the n x m cosine similarity matrix, with no loops.

Reported: [OpenAI, machine learning engineer, onsite](https://prachub.com/interview-questions/implement-vectorized-numpy-ops-and-explain-broadcasting); [Meta, nearest neighbour search](https://experiences.toptechtransition.com/role/ml-engineer).

<details><summary>Hint and what they will check</summary>

For distances use |x|^2 + |y|^2 - 2xy. It needs far less memory than building an n x m x d array.

**They will check:** Tiny negative numbers before the square root, rows of zeros, and how much memory each version needs.

</details>

<details><summary>Answer</summary>

```python
def pairwise_distance(X, Y):
    squared = (X ** 2).sum(1)[:, None] + (Y ** 2).sum(1)[None, :] - 2 * X @ Y.T
    return np.sqrt(np.maximum(squared, 0))


def cosine_similarity(X, Y):
    def unit(A):
        length = np.linalg.norm(A, axis=1, keepdims=True)
        return A / np.where(length == 0, 1, length)
    return unit(X) @ unit(Y).T
```

</details>

<a id="np-softmax"></a>

### 6. Stable softmax and cross-entropy

Medium · **Must do** · All companies · Use NumPy

Write softmax for a batch of scores and the cross-entropy loss. It must survive scores like [1000, 1001, 1002].

Reported: [Waymo, machine learning engineer, phone screen, December 2026](https://prachub.com/interview-questions/implement-stable-softmax-multi-head-attention-and-a-cnn-layer-in-numpy); [OpenAI, machine learning engineer, onsite](https://prachub.com/interview-questions/implement-vectorized-numpy-ops-and-explain-broadcasting).

<details><summary>Hint and what they will check</summary>

Subtract the largest score of each row first. The result is the same and nothing overflows.

**They will check:** The right axis, keepdims, and using log-softmax for the loss instead of log(softmax).

</details>

<details><summary>Answer</summary>

```python
def log_softmax(z):
    z = z - z.max(axis=-1, keepdims=True)
    return z - np.log(np.exp(z).sum(axis=-1, keepdims=True))


def softmax(z):
    return np.exp(log_softmax(z))


def cross_entropy(z, y):
    return -log_softmax(z)[np.arange(len(y)), y].mean()
```

</details>

<a id="np-conv2d"></a>

### 7. 2D convolution

Hard · Senior rounds · Use NumPy

Write `conv2d(image, kernel, stride, padding)` for one channel.

Reported: [Tesla, software engineer, December 2026](https://prachub.com/interview-questions/implement-2d-convolution-in-numpy-and-count-the-kernel-weights); [Waymo, machine learning engineer, December 2026](https://prachub.com/interview-questions/implement-stable-softmax-multi-head-attention-and-a-cnn-layer-in-numpy).

<details><summary>Hint and what they will check</summary>

sliding_window_view gives every patch at once. einsum multiplies each patch with the kernel and adds up.

**They will check:** The output size formula: (size + 2 * padding - kernel) // stride + 1.

</details>

<details><summary>Answer</summary>

```python
from numpy.lib.stride_tricks import sliding_window_view


def conv2d(image, kernel, stride=1, padding=0):
    image = np.pad(image, padding)
    patches = sliding_window_view(image, kernel.shape)[::stride, ::stride]
    return np.einsum("ijkl,kl->ij", patches, kernel)
```

</details>

## Data preparation and evaluation

Often the first 20 minutes of a longer coding round.

<a id="train-test-split"></a>

### 8. Train/test split and k-fold

Easy · **Must do** · All companies · Use NumPy

Write `split(X, y, test_size, seed)` and a `kfold(n, k, seed)` that yields train and test positions.

Reported: [Wells Fargo](https://dataford.io/interview-guides/wells-fargo/data-scientist) (cross-validation in Python); [listed on PracHub without a company](https://prachub.com/interview-questions/implement-k-fold-and-hold-out-splits-and-compare-train-hold-out-and-cv-accuracy).

<details><summary>Hint and what they will check</summary>

Shuffle positions once, then slice. array_split handles sizes that do not divide evenly.

**They will check:** The same seed gives the same split, and no row is in both parts.

</details>

<details><summary>Answer</summary>

```python
def split(X, y, test_size=0.25, seed=0):
    order = np.random.default_rng(seed).permutation(len(X))
    n_test = int(round(len(X) * test_size))
    test, train = order[:n_test], order[n_test:]
    return X[train], X[test], y[train], y[test]


def kfold(n, k=5, seed=0):
    parts = np.array_split(np.random.default_rng(seed).permutation(n), k)
    for i in range(k):
        yield np.concatenate(parts[:i] + parts[i + 1:]), parts[i]
```

</details>

<a id="confusion-metrics"></a>

### 9. Confusion matrix, precision, recall and F1

Easy · **Must do** · All companies · Use NumPy

Return all four numbers from true and predicted labels.

<details><summary>Hint and what they will check</summary>

Count the four cases with boolean masks.

**They will check:** Nothing predicted positive, which makes precision 0 divided by 0.

</details>

<details><summary>Answer</summary>

```python
def scores(y_true, y_pred):
    y_true, y_pred = np.asarray(y_true, bool), np.asarray(y_pred, bool)
    tp = (y_true & y_pred).sum()
    fp = (~y_true & y_pred).sum()
    fn = (y_true & ~y_pred).sum()
    tn = (~y_true & ~y_pred).sum()
    precision = tp / (tp + fp) if tp + fp else 0.0
    recall = tp / (tp + fn) if tp + fn else 0.0
    f1 = 2 * precision * recall / (precision + recall) if precision + recall else 0.0
    return {"matrix": [[tn, fp], [fn, tp]], "precision": precision, "recall": recall, "f1": f1}
```

</details>

<a id="roc-auc"></a>

### 10. ROC-AUC from ranks

Medium · **Must do** · All companies · Use NumPy

Write `roc_auc(y, score)` without sklearn, correct for tied scores.

Seen: [listed on PracHub without a company, with tied scores](https://prachub.com/interview-questions/roc-auc-from-scratch-with-tied-scores).

<details><summary>Hint and what they will check</summary>

AUC is the chance that a random positive scores above a random negative. Ranks give that chance directly.

**They will check:** Ties need the average rank, and only one class present has no answer.

</details>

<details><summary>Answer</summary>

```python
def roc_auc(y, score):
    y = np.asarray(y, bool)
    pos, neg = y.sum(), (~y).sum()
    if pos == 0 or neg == 0:
        return float("nan")
    _, group, count = np.unique(score, return_inverse=True, return_counts=True)
    last = np.cumsum(count)
    rank = (last - (count - 1) / 2)[group]          # average rank inside each tie
    return (rank[y].sum() - pos * (pos + 1) / 2) / (pos * neg)
```

</details>

<a id="pr-curve"></a>

### 11. Precision-recall curve and average precision

Medium · **Must do** · Product companies and startups · Use NumPy

Return precision and recall at every threshold, then average precision.

Reported: [Microsoft, data scientist, technical screen, November 2025](https://prachub.com/interview-questions/compute-and-plot-a-precision-recall-curve-2); [Google, data scientist](https://prachub.com/companies/google/positions/data-scientist/categories/coding-and-algorithms).

<details><summary>Hint and what they will check</summary>

Sort by score, count true positives with cumsum, and keep only the last row of each tied score.

**They will check:** Ties, no positives at all, and why this curve beats ROC when positives are rare.

</details>

<details><summary>Answer</summary>

```python
def pr_curve(y, score):
    order = np.argsort(-np.asarray(score), kind="stable")
    y, score = np.asarray(y)[order], np.asarray(score)[order]
    last_of_tie = np.append(np.diff(score) != 0, True)
    tp = np.cumsum(y)[last_of_tie]
    shown = np.flatnonzero(last_of_tie) + 1
    precision = tp / shown
    recall = tp / max(y.sum(), 1)
    return precision, recall


def average_precision(y, score):
    precision, recall = pr_curve(y, score)
    return (np.diff(recall, prepend=0) * precision).sum()
```

</details>

<a id="bootstrap-ci"></a>

### 12. Percentage RMSE with a bootstrap interval

Medium · **Must do** · Product companies and startups · Use NumPy

Compute the root mean square of the percentage error, then a 95% interval by resampling.

Reported: [Google, data scientist, technical screen](https://prachub.com/coding-questions/implement-percentage-rmse-and-bootstrap-its-ci).

<details><summary>Hint and what they will check</summary>

Draw row positions with replacement many times, compute the metric each time, take the 2.5 and 97.5 percentiles.

**They will check:** Rows with an actual value of 0, a fixed seed, and when the bootstrap is not reliable (few rows, heavy tails).

</details>

<details><summary>Answer</summary>

```python
def prmse(actual, predicted):
    keep = actual != 0
    return np.sqrt((((predicted[keep] - actual[keep]) / actual[keep]) ** 2).mean())


def bootstrap_ci(actual, predicted, metric, times=2000, seed=0):
    rng = np.random.default_rng(seed)
    n = len(actual)
    results = []
    for _ in range(times):
        rows = rng.integers(0, n, n)
        results.append(metric(actual[rows], predicted[rows]))
    return np.percentile(results, [2.5, 97.5])
```

</details>

<a id="quantile-loss"></a>

### 13. The number that minimises each loss

Medium · Product companies and startups · Use NumPy

For a list of numbers, find the single value that minimises squared error, absolute error and the 90% quantile loss. Check it by trying many values.

Reported: [Google, data scientist, technical screen](https://prachub.com/coding-questions/minimize-l2-l1-and-quantile-losses).

<details><summary>Hint and what they will check</summary>

The answers are the mean, the median and the 90th percentile.

**They will check:** Saying why the median ignores outliers. This links to quantile forecasts.

</details>

<details><summary>Answer</summary>

```python
def quantile_loss(values, guess, tau):
    gap = values - guess
    return np.where(gap >= 0, tau * gap, (tau - 1) * gap).sum()


def best_guess(values, tau):
    values = np.sort(values)                  # some data point is always a minimum
    losses = [quantile_loss(values, v, tau) for v in values]
    return values[int(np.argmin(losses))]
```

</details>

## Regression and classification models

Learn linear and logistic regression first. Be able to write both with no notes.

<a id="linear-regression"></a>

### 14. Linear regression

Easy · **Must do** · All companies · Use NumPy

Fit weights in two ways: the direct formula and gradient descent. Show that both agree.

Reported: [Uber, machine learning engineer, technical screen, March 2026](https://prachub.com/interview-questions/implement-linear-and-logistic-regression); [Pinterest, machine learning engineer, online assessment, October 2026](https://prachub.com/interview-questions/implement-linear-regression-with-batch-gradient-descent-from-scratch); [Amazon, data scientist, gradient descent for linear regression](https://prachub.com/interview-questions/write-and-explain-gradient-descent-pseudocode).

<details><summary>Hint and what they will check</summary>

Add a column of ones for the intercept. The gradient is X^T (prediction - y) / n.

**They will check:** Vectorised code, a falling loss, the effect of the learning rate, and using lstsq instead of inverting a matrix.

</details>

<details><summary>Answer</summary>

```python
def add_ones(X):
    return np.column_stack([np.ones(len(X)), X])


def fit_direct(X, y):
    return np.linalg.lstsq(add_ones(X), y, rcond=None)[0]


def fit_gradient(X, y, rate=0.1, steps=2000):
    A = add_ones(X)
    w = np.zeros(A.shape[1])
    losses = []
    for _ in range(steps):
        error = A @ w - y
        losses.append((error ** 2).mean())
        w -= rate * 2 / len(y) * A.T @ error
    return w, losses
```

</details>

<a id="knn"></a>

### 15. k-nearest neighbours

Easy · **Must do** · All companies · Use NumPy

Write a classifier with fit and predict.

Reported: [Pinterest, machine learning engineer, online assessment, October 2026](https://prachub.com/interview-questions/implement-a-k-nearest-neighbors-classifier-from-scratch); [listed for a data scientist onsite, no company named](https://prachub.com/interview-questions/implement-knn-from-scratch); Adobe, in [Book 7 in this repo](../../interviews/Book7_Companies/).

<details><summary>Hint and what they will check</summary>

There is nothing to train. Compute all distances, take the k smallest, and let them vote.

**They will check:** Scale the features first, how you break a tied vote, and the cost of a prediction.

</details>

<details><summary>Answer</summary>

```python
class KNN:
    def __init__(self, k=5):
        self.k = k

    def fit(self, X, y):
        self.X, self.y = X, y
        self.classes = np.unique(y)
        return self

    def predict(self, X):
        distance = ((X[:, None, :] - self.X[None, :, :]) ** 2).sum(axis=2)
        nearest = np.argsort(distance, axis=1, kind="stable")[:, :self.k]
        votes = (self.y[nearest][:, :, None] == self.classes).sum(axis=1)
        return self.classes[votes.argmax(axis=1)]      # a tie goes to the smaller label
```

</details>

<a id="logistic-regression"></a>

### 16. Logistic regression

Medium · **Must do** · All companies · Use NumPy

Binary classifier with gradient descent, an L2 penalty and no overflow warnings.

Reported: [Yahoo, machine learning engineer, November 2026](https://prachub.com/interview-questions/implement-binary-logistic-regression-from-scratch-with-numpy); [Uber, machine learning engineer, technical screen, March 2026](https://prachub.com/interview-questions/implement-linear-and-logistic-regression).

<details><summary>Hint and what they will check</summary>

The gradient has the same form as in linear regression. Only the prediction changes, through the sigmoid.

**They will check:** A stable sigmoid, no penalty on the intercept, log loss instead of squared error, and a stopping rule.

</details>

<details><summary>Answer</summary>

```python
def sigmoid(z):
    out = np.empty_like(z, dtype=float)
    up = z >= 0
    out[up] = 1 / (1 + np.exp(-z[up]))
    out[~up] = np.exp(z[~up]) / (1 + np.exp(z[~up]))
    return out


class LogisticRegression:
    def __init__(self, rate=0.5, steps=5000, l2=0.0, tol=1e-7):
        self.rate, self.steps, self.l2, self.tol = rate, steps, l2, tol

    def fit(self, X, y):
        n, d = X.shape
        self.w, self.b = np.zeros(d), 0.0
        for _ in range(self.steps):
            error = self.predict_proba(X) - y
            grad_w = X.T @ error / n + self.l2 * self.w
            grad_b = error.mean()
            self.w -= self.rate * grad_w
            self.b -= self.rate * grad_b
            if max(np.abs(grad_w).max(), abs(grad_b)) < self.tol:
                break
        return self

    def predict_proba(self, X):
        return sigmoid(X @ self.w + self.b)

    def predict(self, X, threshold=0.5):
        return (self.predict_proba(X) >= threshold).astype(int)
```

</details>

<a id="ridge-lasso"></a>

### 17. Ridge and lasso regression

Medium · Product companies and startups · Use NumPy

Add an L2 penalty with the direct formula, and an L1 penalty with coordinate descent.

<details><summary>Hint and what they will check</summary>

Ridge adds a number to the diagonal. Lasso updates one weight at a time and pushes small ones to exactly 0.

**They will check:** Why L1 gives exact zeros, why features must be scaled, and no penalty on the intercept.

</details>

<details><summary>Answer</summary>

```python
def ridge(X, y, alpha):
    mean_x, mean_y = X.mean(0), y.mean()
    A = X - mean_x
    w = np.linalg.solve(A.T @ A + alpha * np.eye(X.shape[1]), A.T @ (y - mean_y))
    return w, mean_y - mean_x @ w


def lasso(X, y, alpha, rounds=500):
    n, d = X.shape
    mean_x, mean_y = X.mean(0), y.mean()
    A, t = X - mean_x, y - mean_y
    w = np.zeros(d)
    size = (A ** 2).sum(0) / n
    for _ in range(rounds):
        for j in range(d):
            rest = t - A @ w + A[:, j] * w[j]
            pull = A[:, j] @ rest / n
            w[j] = np.sign(pull) * max(abs(pull) - alpha, 0) / size[j]
    return w, mean_y - mean_x @ w
```

</details>

<a id="naive-bayes"></a>

### 18. Naive Bayes

Medium · All companies · Use NumPy

Gaussian version with fit and predict.

Reported: [Pinterest, machine learning engineer, online assessment, February 2026](https://prachub.com/interview-questions/implement-naive-bayes-classifier-from-scratch).

<details><summary>Hint and what they will check</summary>

For each class keep the mean, variance and share. Add logs instead of multiplying tiny numbers.

**They will check:** Log-probabilities, a small number added to the variance, and naming the variant you chose.

</details>

<details><summary>Answer</summary>

```python
class GaussianNB:
    def fit(self, X, y):
        self.classes = np.unique(y)
        self.mean = np.array([X[y == c].mean(0) for c in self.classes])
        self.var = np.array([X[y == c].var(0) for c in self.classes]) + 1e-9 * X.var(0).max()
        self.log_prior = np.log([np.mean(y == c) for c in self.classes])
        return self

    def predict(self, X):
        gap = X[:, None, :] - self.mean
        log_like = -0.5 * (np.log(2 * np.pi * self.var) + gap ** 2 / self.var).sum(2)
        return self.classes[(log_like + self.log_prior).argmax(1)]
```

</details>

<a id="softmax-regression"></a>

### 19. Logistic regression for many classes

Medium · Product companies and startups · Use NumPy

Extend the binary model to several classes.

Seen: [a listed follow-up to Yahoo's logistic regression question](https://prachub.com/interview-questions/implement-binary-logistic-regression-from-scratch-with-numpy).

<details><summary>Hint and what they will check</summary>

Turn labels into one-hot rows. The gradient is X^T (probabilities - one-hot) / n.

**They will check:** Shapes: weights are features x classes.

</details>

<details><summary>Answer</summary>

```python
def fit_softmax(X, y, classes, rate=0.5, steps=3000, l2=1e-3):
    A = np.column_stack([np.ones(len(X)), X])
    target = np.eye(classes)[y]
    W = np.zeros((A.shape[1], classes))
    for _ in range(steps):
        z = A @ W
        p = np.exp(z - z.max(1, keepdims=True))
        p /= p.sum(1, keepdims=True)
        penalty = l2 * W
        penalty[0] = 0                          # leave the intercept alone
        W -= rate * (A.T @ (p - target) / len(X) + penalty)
    return W


def predict_softmax(W, X):
    return (np.column_stack([np.ones(len(X)), X]) @ W).argmax(1)
```

</details>

<a id="decision-tree"></a>

### 20. Decision tree with Gini

Hard · **Must do** · Product companies and startups · Use NumPy

Binary splits, a depth limit and a minimum leaf size.

Reported: [Pinterest, machine learning engineer, online assessment, October 2026](https://prachub.com/interview-questions/implement-a-decision-tree-classifier-and-a-bagging-ensemble-from-scratch); [listed on PracHub without a company, with pruning](https://prachub.com/interview-questions/implement-a-cart-decision-tree-classifier-with-gini-splits-and-pre-pruning).

<details><summary>Hint and what they will check</summary>

For each feature, sort the values and use running class counts, so every cut is checked in one pass.

**They will check:** A fast split search, stopping rules, and equal values that cannot be split.

</details>

<details><summary>Answer</summary>

```python
class DecisionTree:
    def __init__(self, max_depth=5, min_leaf=1, max_features=None, seed=0):
        self.max_depth, self.min_leaf = max_depth, min_leaf
        self.max_features, self.rng = max_features, np.random.default_rng(seed)

    def fit(self, X, y):
        self.classes, codes = np.unique(y, return_inverse=True)
        self.root = self._grow(X, np.eye(len(self.classes))[codes], 0)
        return self

    def _best_split(self, X, Y):
        n, d = X.shape
        columns = np.arange(d)
        if self.max_features:
            columns = self.rng.choice(d, self.max_features, replace=False)
        best = (1 - ((Y.mean(0)) ** 2).sum() - 1e-12, None, None)
        for j in columns:
            order = np.argsort(X[:, j])
            x, left = X[order, j], np.cumsum(Y[order], axis=0)[:-1]
            right = left[-1] + Y[order][-1] - left
            n_left = np.arange(1, n)
            n_right = n - n_left
            gini = (n_left - (left ** 2).sum(1) / n_left
                    + n_right - (right ** 2).sum(1) / n_right) / n
            allowed = (x[1:] > x[:-1]) & (n_left >= self.min_leaf) & (n_right >= self.min_leaf)
            gini = np.where(allowed, gini, np.inf)
            i = gini.argmin() if n > 1 else None
            if i is not None and gini[i] < best[0]:
                best = (gini[i], j, (x[i] + x[i + 1]) / 2)
        return best[1], best[2]

    def _grow(self, X, Y, depth):
        node = {"class": self.classes[Y.sum(0).argmax()]}
        if depth < self.max_depth and len(X) >= 2:
            j, cut = self._best_split(X, Y)
            if j is not None:
                go_left = X[:, j] <= cut
                node.update(feature=j, cut=cut,
                            left=self._grow(X[go_left], Y[go_left], depth + 1),
                            right=self._grow(X[~go_left], Y[~go_left], depth + 1))
        return node

    def predict(self, X):
        out = []
        for row in X:
            node = self.root
            while "feature" in node:
                node = node["left"] if row[node["feature"]] <= node["cut"] else node["right"]
            out.append(node["class"])
        return np.array(out)
```

</details>

<a id="random-forest"></a>

### 21. Random forest

Hard · Product companies and startups · Use NumPy

Build many trees and let them vote. Use the tree above.

Reported: [Microsoft, software engineer, technical screen, October 2026](https://prachub.com/interview-questions/implement-a-random-forest-classifier-from-scratch); [Pinterest asks bagging, October 2026](https://prachub.com/interview-questions/implement-a-decision-tree-classifier-and-a-bagging-ensemble-from-scratch); Adobe, in [Book 7 in this repo](../../interviews/Book7_Companies/).

<details><summary>Hint and what they will check</summary>

Each tree gets rows drawn with replacement and looks at only some features per split.

**They will check:** Both sources of randomness, a seed, and why averaging lowers variance.

</details>

<details><summary>Answer</summary>

```python
class RandomForest:
    def __init__(self, n_trees=30, max_depth=8, seed=0):
        self.n_trees, self.max_depth, self.seed = n_trees, max_depth, seed

    def fit(self, X, y):
        rng = np.random.default_rng(self.seed)
        features = max(1, int(np.sqrt(X.shape[1])))
        self.classes, self.trees = np.unique(y), []
        for i in range(self.n_trees):
            rows = rng.integers(0, len(X), len(X))
            tree = DecisionTree(self.max_depth, max_features=features, seed=self.seed + i)
            self.trees.append(tree.fit(X[rows], y[rows]))
        return self

    def predict(self, X):
        votes = np.array([t.predict(X) for t in self.trees])
        counts = (votes[:, :, None] == self.classes).sum(0)
        return self.classes[counts.argmax(1)]
```

</details>

<a id="gradient-boosting"></a>

### 22. Gradient boosting for regression

Hard · Product companies and startups · Use NumPy + scikit-learn

Use small sklearn trees as parts and write the boosting loop yourself.

Seen: [listed on PracHub without a company](https://prachub.com/interview-questions/gradient-boosting-regressor-from-scratch).

<details><summary>Hint and what they will check</summary>

Start from the mean. Each new tree learns what is still wrong, and you add a small part of it.

**They will check:** The learning rate, the number of trees, and early stopping.

</details>

<details><summary>Answer</summary>

```python
from sklearn.tree import DecisionTreeRegressor


class GradientBoosting:
    def __init__(self, n_trees=100, rate=0.1, max_depth=3):
        self.n_trees, self.rate, self.max_depth = n_trees, rate, max_depth

    def fit(self, X, y):
        self.start, self.trees = y.mean(), []
        prediction = np.full(len(y), self.start)
        for _ in range(self.n_trees):
            tree = DecisionTreeRegressor(max_depth=self.max_depth, random_state=0)
            tree.fit(X, y - prediction)
            prediction += self.rate * tree.predict(X)
            self.trees.append(tree)
        return self

    def predict(self, X):
        return self.start + self.rate * sum(t.predict(X) for t in self.trees)
```

</details>

## Clustering and dimension reduction

K-means turned up in more of the reports I read than any other from-scratch question.

<a id="kmeans"></a>

### 23. K-means

Medium · **Must do** · All companies · Use NumPy

Return labels and centres. Then vectorise it, which is the usual follow-up.

Reported: [Microsoft, senior applied scientist, posted April 2026](https://leetcode.com/discuss/post/7791470/microsoft-senior-applied-scientist-l63-i-jvy4/); [Microsoft, data scientist, onsite](https://prachub.com/interview-questions/implement-robust-k-means-from-scratch); [Meta, machine learning engineer, technical screen, September 2026](https://prachub.com/interview-questions/implement-k-means-clustering-from-scratch-3); [Google, machine learning engineer, Bengaluru, 2019](https://leetcode.com/discuss/interview-experience/512591/google-machine-learning-engineer-bangalore-dec-2019-reject/); [G42, senior machine learning engineer, November 2026](https://experiences.toptechtransition.com/role/ml-engineer).

<details><summary>Hint and what they will check</summary>

Repeat two steps: give each point to its nearest centre, then move each centre to the average of its points.

**They will check:** Good starting centres (k-means++), an empty cluster, a stopping rule, several restarts, and how to choose k.

</details>

<details><summary>Answer</summary>

```python
def kmeans(X, k, steps=100, restarts=5, seed=0):
    rng = np.random.default_rng(seed)
    best = (np.inf, None, None)
    for _ in range(restarts):
        # k-means++: prefer starting points far from the centres already chosen
        centres = X[[rng.integers(len(X))]]
        while len(centres) < k:
            gap = ((X[:, None] - centres) ** 2).sum(2).min(1)
            chance = gap / gap.sum() if gap.sum() else None
            centres = np.vstack([centres, X[rng.choice(len(X), p=chance)]])
        for _ in range(steps):
            distance = ((X[:, None] - centres) ** 2).sum(2)
            labels = distance.argmin(1)
            new = np.array([X[labels == j].mean(0) if (labels == j).any()
                            else X[distance.min(1).argmax()] for j in range(k)])
            if np.allclose(new, centres):
                break
            centres = new
        inertia = ((X - centres[labels]) ** 2).sum()
        if inertia < best[0]:
            best = (inertia, labels, centres)
    return best
```

</details>

<a id="pca"></a>

### 24. PCA

Medium · **Must do** · All companies · Use NumPy

Return the main directions, the share of variance each explains, and the reduced data.

Seen: [listed on PracHub without a company](https://prachub.com/interview-questions/pca-from-scratch-via-eigendecomposition).

<details><summary>Hint and what they will check</summary>

Centre the data, then use SVD. The rows of Vt are the directions.

**They will check:** Centring, scaling when units differ, and that a direction's sign can flip.

</details>

<details><summary>Answer</summary>

```python
def pca(X, k):
    centred = X - X.mean(0)
    U, S, Vt = np.linalg.svd(centred, full_matrices=False)
    variance = S ** 2 / (len(X) - 1)
    return centred @ Vt[:k].T, Vt[:k], variance[:k] / variance.sum()
```

</details>

## Sampling and probability in code

Google, LinkedIn, Amazon, Uber and Waymo data science reports each include one of these.

<a id="coin-pvalue"></a>

### 25. Is this coin fair? Test it by simulation

Easy · **Must do** · Product companies and startups · Use NumPy

Simulate fair coins, then return the two-sided p-value for what you saw.

Reported: [Google, data scientist, onsite](https://prachub.com/coding-questions/simulate-coin-flips-to-determine-fairness-via-empirical-distribution).

<details><summary>Hint and what they will check</summary>

Count how often a fair coin lands at least as far from n/2 as yours did.

**They will check:** Two-sided, a fixed seed, and reading the p-value correctly.

</details>

<details><summary>Answer</summary>

```python
def coin_p_value(heads, n, times=100_000, seed=0):
    simulated = np.random.default_rng(seed).binomial(n, 0.5, times)
    return (np.abs(simulated - n / 2) >= abs(heads - n / 2)).mean()
```

</details>

<a id="reservoir"></a>

### 26. Sample k items from an endless stream

Medium · **Must do** · Product companies and startups · Use Python

Every item must have the same chance, and you do not know the length.

Reported: [LinkedIn, data scientist, February 2026](https://prachub.com/companies/linkedin/positions/data-scientist/categories/coding-and-algorithms); [Amazon, data scientist, onsite](https://prachub.com/coding-questions/implement-reservoir-sampling-analyze-time-and-space-complexity).

<details><summary>Hint and what they will check</summary>

Keep the first k. The item at position i then replaces a random slot with chance k / i.

**They will check:** Prove the chance is k/n. Memory must stay at k items.

</details>

<details><summary>Answer</summary>

```python
import random


def reservoir_sample(stream, k, seed=None):
    rng, kept = random.Random(seed), []
    for i, item in enumerate(stream, 1):
        if i <= k:
            kept.append(item)
        else:
            slot = rng.randrange(i)
            if slot < k:
                kept[slot] = item
    return kept
```

</details>

<a id="weighted-sampling"></a>

### 27. Draw from a loaded die

Medium · Product companies and startups · Use NumPy

Draw many numbers where each side has its own chance, using only uniform random numbers. Then draw k without repeats.

Reported: [LinkedIn, data scientist, October 2025](https://prachub.com/companies/linkedin/positions/data-scientist/categories/coding-and-algorithms); [Uber, data scientist, without replacement, October 2025](https://prachub.com/coding-questions/implement-weighted-sampling-without-replacement).

<details><summary>Hint and what they will check</summary>

Running totals plus searchsorted. Without repeats: give each item the key log(u) / weight and keep the k largest.

**They will check:** No loops, weights that do not sum to 1, and a side with weight 0.

</details>

<details><summary>Answer</summary>

```python
def roll(weights, size, rng):
    edge = np.cumsum(weights)
    return np.searchsorted(edge, rng.random(size) * edge[-1], side="right")


def pick_without_repeats(weights, k, rng):
    with np.errstate(divide="ignore"):
        keys = np.log(rng.random(len(weights))) / np.asarray(weights, float)
    return np.argsort(-keys)[:k]
```

</details>

<a id="disk"></a>

### 28. Random points in a circle

Medium · Product companies and startups · Use NumPy

Spread points evenly inside a circle, without throwing any away.

Reported: [Waymo, data scientist, September 2026](https://prachub.com/interview-questions/sample-points-uniformly-from-a-unit-disk); [Meesho, data scientist 1, Bengaluru, April 2025](https://leetcode.com/discuss/interview-experience/6746173/).

<details><summary>Hint and what they will check</summary>

A random angle, and the square root of a random number for the radius.

**They will check:** Why a plain random radius puts too many points in the middle.

</details>

<details><summary>Answer</summary>

```python
def points_in_circle(n, radius, rng):
    angle = rng.uniform(0, 2 * np.pi, n)
    r = radius * np.sqrt(rng.random(n))
    return np.column_stack([r * np.cos(angle), r * np.sin(angle)])
```

</details>

<a id="rand10"></a>

### 29. Build a fair 1 to 10 from a fair 1 to 7

Medium · Product companies and startups · Use Python

You only have a function that returns 1 to 7. Return 1 to 10 with equal chances.

Reported: [LinkedIn, machine learning engineer, posted December 2025](https://leetcode.com/discuss/post/7405614/linkedin-software-engineer-machine-learn-l9pd/).

<details><summary>Hint and what they will check</summary>

Two draws give 49 equal cases. Use 40 of them and draw again for the other 9.

**They will check:** Equal chances, and the expected number of draws.

</details>

<details><summary>Answer</summary>

```python
import random


def rand7():
    return random.randint(1, 7)


def rand10():
    while True:
        case = (rand7() - 1) * 7 + rand7()       # 1 to 49, all equally likely
        if case <= 40:
            return (case - 1) % 10 + 1
```

</details>

<a id="pdf-cdf"></a>

### 30. Turn a density curve into a cumulative curve

Medium · Product companies and startups · Use NumPy

Given points (x, f(x)), return a function for P(X <= q).

Reported: [Uber, data scientist, technical screen](https://prachub.com/coding-questions/convert-a-pdf-to-a-cdf); [Uber, data scientist](https://prachub.com/companies/uber/positions/data-scientist/categories/coding-and-algorithms).

<details><summary>Hint and what they will check</summary>

Add up trapezoids, divide by the total area, and handle q between two points.

**They will check:** Unsorted points, negative values, area not equal to 1, and q outside the range.

</details>

<details><summary>Answer</summary>

```python
def make_cdf(x, f):
    order = np.argsort(x)
    x, f = np.asarray(x, float)[order], np.maximum(np.asarray(f, float)[order], 0)
    area = np.concatenate([[0], np.cumsum((f[1:] + f[:-1]) / 2 * np.diff(x))])

    def cdf(q):
        if q <= x[0]:
            return 0.0
        if q >= x[-1]:
            return 1.0
        i = np.searchsorted(x, q, side="right") - 1
        step = q - x[i]
        slope = (f[i + 1] - f[i]) / (x[i + 1] - x[i])
        return (area[i] + f[i] * step + slope * step ** 2 / 2) / area[-1]

    return cdf
```

</details>

## Text and neural networks

For product companies and for roles that mention NLP, deep learning or GenAI.

<a id="next-word"></a>

### 31. Next-word predictor

Easy · **Must do** · Product companies and startups · Use Python

From tokenised sentences, return the word that most often follows a given word. Lookups must be instant.

Reported: [Google, data scientist, online assessment](https://prachub.com/coding-questions/build-a-next-word-predictor); [Google, data scientist](https://prachub.com/companies/google/positions/data-scientist/categories/coding-and-algorithms).

<details><summary>Hint and what they will check</summary>

Count followers in a dictionary of counters, then store the best one for each word.

**They will check:** Unknown words, ties in alphabetical order, and preparing once so each lookup is O(1).

</details>

<details><summary>Answer</summary>

```python
from collections import Counter, defaultdict


def train_next_word(sentences):
    followers = defaultdict(Counter)
    for words in sentences:
        for a, b in zip(words, words[1:]):
            followers[a][b] += 1
    return {a: min(c, key=lambda w: (-c[w], w)) for a, c in followers.items()}


model = train_next_word([["i", "am", "here"], ["i", "am", "sam"], ["i", "do"]])
print(model.get("i"), model.get("am"), model.get("here"))   # am here None
```

</details>

<a id="tfidf"></a>

### 32. TF-IDF and document search

Medium · **Must do** · All companies · Use NumPy

Turn documents into vectors with fit and transform, then rank them against a query.

Reported: [Thumbtack, data scientist, onsite](https://prachub.com/interview-questions/implement-tfidf-with-sparse-matrices); [Raiffeisenbank, machine learning engineer, technical screen, April 2026](https://prachub.com/interview-questions/tf-idf-from-scratch-implementation-sparse-storage-for-millions-of-terms-complexity).

<details><summary>Hint and what they will check</summary>

Word count times log of how rare the word is. Scale each row to length 1, and a dot product becomes cosine similarity.

**They will check:** Words not seen in training, empty documents, and why real systems use sparse matrices.

</details>

<details><summary>Answer</summary>

```python
import re


class TfIdf:
    def words(self, text):
        return re.findall(r"[a-z0-9]+", text.lower())

    def fit(self, docs):
        sets = [set(self.words(d)) for d in docs]
        self.vocab = {w: i for i, w in enumerate(sorted(set().union(*sets)))}
        seen = np.array([sum(w in s for s in sets) for w in self.vocab])
        self.idf = np.log((1 + len(docs)) / (1 + seen)) + 1
        return self

    def transform(self, docs):
        out = np.zeros((len(docs), len(self.vocab)))
        for r, d in enumerate(docs):
            for w in self.words(d):
                if w in self.vocab:
                    out[r, self.vocab[w]] += 1
        out *= self.idf
        length = np.linalg.norm(out, axis=1, keepdims=True)
        return out / np.where(length == 0, 1, length)


def search(query, docs):
    model = TfIdf().fit(docs)
    score = model.transform(docs) @ model.transform([query])[0]
    return np.argsort(-score, kind="stable"), score
```

</details>

<a id="two-layer-net"></a>

### 33. Neural network with one hidden layer

Hard · **Must do** · Product companies and startups · Use NumPy

Forward pass, loss, backward pass and training for a yes/no target. Check the gradients numerically.

Reported: [Anthropic, software engineer, onsite, September 2025](https://prachub.com/interview-questions/implement-and-derive-backprop-from-scratch).

<details><summary>Hint and what they will check</summary>

Go backwards one layer at a time. With sigmoid and log loss, the error at the output is simply (p - y).

**They will check:** Correct shapes, a loss that never gives NaN, a gradient check, and small random starting weights.

</details>

<details><summary>Answer</summary>

```python
def init(d, hidden, seed=0):
    rng = np.random.default_rng(seed)
    return {"W1": rng.normal(0, 1 / np.sqrt(d), (d, hidden)), "b1": np.zeros(hidden),
            "W2": rng.normal(0, 1 / np.sqrt(hidden), hidden), "b2": np.zeros(1)}


def loss_and_grads(p, X, y):
    hidden = np.tanh(X @ p["W1"] + p["b1"])
    z = hidden @ p["W2"] + p["b2"]
    loss = (np.logaddexp(0, z) - y * z).mean()       # log loss straight from z, no overflow
    dz = (0.5 * (1 + np.tanh(z / 2)) - y) / len(y)   # sigmoid(z) - y
    dh = np.outer(dz, p["W2"]) * (1 - hidden ** 2)
    return loss, {"W1": X.T @ dh, "b1": dh.sum(0), "W2": hidden.T @ dz, "b2": dz.sum(keepdims=True)}


def train(X, y, hidden=8, rate=0.5, steps=3000):
    p = init(X.shape[1], hidden)
    for _ in range(steps):
        _, grads = loss_and_grads(p, X, y)
        for name in p:
            p[name] -= rate * grads[name]
    return p


def gradient_check(p, X, y, eps=1e-6):
    _, grads = loss_and_grads(p, X, y)
    worst = 0
    for name in p:
        for i in np.ndindex(p[name].shape):
            old = p[name][i]
            p[name][i] = old + eps
            up = loss_and_grads(p, X, y)[0]
            p[name][i] = old - eps
            down = loss_and_grads(p, X, y)[0]
            p[name][i] = old
            worst = max(worst, abs((up - down) / (2 * eps) - grads[name][i]))
    return worst
```

</details>

<a id="attention"></a>

### 34. Self-attention with a mask, then multi-head

Hard · **Must do** · Product companies and startups · Use NumPy

Write attention for one sequence. Add a mask so a word cannot see later words, then split it into heads.

Reported: [Microsoft, senior applied scientist, posted April 2026](https://leetcode.com/discuss/post/7791470/microsoft-senior-applied-scientist-l63-i-jvy4/); [Meta, machine learning engineer, November 2026](https://prachub.com/interview-questions/implement-multi-head-attention-head-splitting-scaled-dot-product-and-masking); [ByteDance, software engineer, October 2026](https://prachub.com/interview-questions/implement-multi-head-self-attention-from-scratch-with-projections-and-masking); [Waymo, December 2026](https://prachub.com/interview-questions/implement-stable-softmax-multi-head-attention-and-a-cnn-layer-in-numpy); Google, in [Book 7 in this repo](../../interviews/Book7_Companies/).

<details><summary>Hint and what they will check</summary>

Scores are Q K^T / sqrt(d). Set hidden positions to minus infinity before the softmax.

**They will check:** The mask goes in before the softmax, why you divide by sqrt(d), and the reshape order for heads.

</details>

<details><summary>Answer</summary>

```python
def attention(Q, K, V, mask=None):
    scores = Q @ K.swapaxes(-1, -2) / np.sqrt(Q.shape[-1])
    if mask is not None:
        scores = np.where(mask, scores, -np.inf)
    scores = scores - scores.max(axis=-1, keepdims=True)
    weights = np.exp(scores)
    weights /= weights.sum(axis=-1, keepdims=True)
    return weights @ V, weights


def multi_head(X, Wq, Wk, Wv, Wo, heads, causal=True):
    n, d = X.shape

    def split(A):                                  # (n, d) -> (heads, n, d / heads)
        return A.reshape(n, heads, d // heads).transpose(1, 0, 2)

    mask = np.tril(np.ones((n, n), bool)) if causal else None
    out, weights = attention(split(X @ Wq), split(X @ Wk), split(X @ Wv), mask)
    return out.transpose(1, 0, 2).reshape(n, d) @ Wo, weights
```

</details>

## End-to-end rounds on a small dataset

Some companies give you a file and one or two hours. Practise the whole path against a clock.

<a id="sklearn-pipeline"></a>

### 35. From raw table to evaluated model

Medium · **Must do** · All companies · Use pandas + scikit-learn

Mixed columns with gaps and few positives. Load, clean, split, train, evaluate and explain. Give yourself 60 minutes.

Reported: [Flipkart, data scientist 2, a 2-hour fraud detection round](https://leetcode.com/discuss/post/6740402/flipkart-data-scientist-2-interview-by-a-is2i/); [Optum](https://dataford.io/interview-guides/optum/data-scientist) (baseline model in a live round).

<details><summary>Hint and what they will check</summary>

Put every cleaning step inside a Pipeline, so the test data never influences it.

**They will check:** No leakage, a baseline first, a metric that suits rare positives, and a clear summary at the end.

</details>

<details><summary>Answer</summary>

```python
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import average_precision_score
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler


def make_data(n=4000, seed=0):
    rng = np.random.default_rng(seed)
    df = pd.DataFrame({"amount": rng.lognormal(4, 1, n), "hour": rng.integers(0, 24, n),
                       "channel": rng.choice(["app", "web", "pos"], n)})
    z = -5 + 0.006 * df["amount"] + 1.5 * (df["hour"] < 5) + 1.0 * (df["channel"] == "web")
    df["fraud"] = rng.random(n) < 1 / (1 + np.exp(-z))
    df.loc[rng.random(n) < 0.05, "amount"] = np.nan
    return df


df = make_data()
df["night"] = (df["hour"] < 5).astype(int)
X, y = df.drop(columns="fraud"), df["fraud"]
X_train, X_test, y_train, y_test = train_test_split(X, y, stratify=y, random_state=0)

numbers = make_pipeline(SimpleImputer(strategy="median"), StandardScaler())
prepare = ColumnTransformer([("num", numbers, ["amount", "night"]),
                             ("cat", OneHotEncoder(handle_unknown="ignore"), ["channel"])])
model = make_pipeline(prepare, LogisticRegression(class_weight="balanced", max_iter=1000))
model.fit(X_train, y_train)

result = average_precision_score(y_test, model.predict_proba(X_test)[:, 1])
print(f"average precision {result:.2f}, against {y_test.mean():.2f} for random guessing")
```

</details>

<a id="only-pandas-numpy"></a>

### 36. A model with only pandas and NumPy

Hard · Product companies and startups · Use pandas + NumPy

The same kind of task, but scikit-learn is not allowed. Reuse your own logistic regression.

Reported: [Nextdoor, machine learning engineer, technical screen, March 2026](https://prachub.com/interview-questions/build-a-model-using-only-pandas-numpy).

<details><summary>Hint and what they will check</summary>

Learn the medians, categories, means and deviations from the training rows only, then apply them to both parts.

**They will check:** Leakage, a category that is new in the test data, and a baseline to compare with.

</details>

<details><summary>Answer</summary>

```python
import pandas as pd


def prepare(train, test, numbers, categories):
    middle = train[numbers].median()
    a, b = train[numbers].fillna(middle), test[numbers].fillna(middle)
    mean, std = a.mean(), a.std().replace(0, 1)
    parts_a, parts_b = [(a - mean) / std], [(b - mean) / std]
    for c in categories:
        for level in sorted(train[c].dropna().unique())[1:]:    # the first level is the base
            parts_a.append((train[c] == level).astype(float).rename(f"{c}={level}"))
            parts_b.append((test[c] == level).astype(float).rename(f"{c}={level}"))
    return pd.concat(parts_a, axis=1).to_numpy(), pd.concat(parts_b, axis=1).to_numpy()


def run(df, target, numbers, categories, seed=0):
    test_rows = np.random.default_rng(seed).random(len(df)) < 0.25
    train, test = df[~test_rows], df[test_rows]
    A, B = prepare(train, test, numbers, categories)
    y_train, y_test = train[target].to_numpy(float), test[target].to_numpy(float)
    model = LogisticRegression(rate=0.5, steps=2000, l2=1e-3).fit(A, y_train)
    p = model.predict_proba(B)
    eps = 1e-12
    log_loss = -(y_test * np.log(p + eps) + (1 - y_test) * np.log(1 - p + eps)).mean()
    base = y_train.mean()
    base_loss = -(y_test * np.log(base) + (1 - y_test) * np.log(1 - base)).mean()
    return log_loss, base_loss
```

</details>
