# ML from scratch sessions

Code only, no theory questions. Write each model from a blank page, then compare. Deep-ML shows only the title until you sign in with a free account, and it runs tests on your code.

[How to use these sessions, and the order to follow](README.md)

| Session | Topic | Length | When |
| --- | --- | --- | --- |
| [1](#ml-from-scratch-session-1-splits-and-basic-scores) | Splits and basic scores | 60 min | Must do before you apply |
| [2](#ml-from-scratch-session-2-linear-regression) | Linear regression | 45 min | Must do before you apply |
| [3](#ml-from-scratch-session-3-logistic-regression-with-the-maths) | Logistic regression, with the maths | 45 min | Must do before you apply |
| [4](#ml-from-scratch-session-4-k-means-and-nearest-neighbours) | K-means and nearest neighbours | 60 min | Must do before you apply |
| [5](#ml-from-scratch-session-5-roc-auc-and-precision-recall) | ROC-AUC and precision-recall | 60 min | Must do before you apply |
| [6](#ml-from-scratch-session-6-decision-tree) | Decision tree | 75 min | Must do before you apply |
| [7](#ml-from-scratch-session-7-from-raw-table-to-scored-model) | From raw table to scored model | 45 min | Must do before you apply |
| [8](#ml-from-scratch-session-8-random-forest-and-boosting) | Random forest and boosting | 90 min | For the long-term plan |
| [9](#ml-from-scratch-session-9-ridge-lasso-and-optimisers) | Ridge, lasso and optimisers | 60 min | For the long-term plan |
| [10](#ml-from-scratch-session-10-naive-bayes-and-pca) | Naive Bayes and PCA | 75 min | For the long-term plan |
| [11](#ml-from-scratch-session-11-sampling-and-simulation) | Sampling and simulation | 90 min | For the long-term plan |
| [12](#ml-from-scratch-session-12-text-and-a-small-neural-network) | Text and a small neural network | 90 min | For the long-term plan |
| [13](#ml-from-scratch-session-13-attention) | Attention | 75 min | For the long-term plan |

## ML from scratch session 1: Splits and basic scores

**Length:** 60 min · **When:** must do before you apply

**Topics:** Train and test split; k-fold and stratified k-fold; confusion matrix; precision, recall and F1.

**1. Your book first**

- **Practice set, questions 8, 9**, write the code yourself, then open the answer:
  - 8: [Train/test split and k-fold](../interview_practice/04_ML_from_scratch.md#train-test-split)
  - 9: [Confusion matrix, precision, recall and F1](../interview_practice/04_ML_from_scratch.md#confusion-metrics)
- **[Book 1, Part 12](../../interviews/Book1_DS_ML/Book1_DS_ML_Part12.md), question 38**
  - Q38: Implement K-fold and stratified K-fold splitting from scratch in NumPy
- **[Book 1, Part 3](../../interviews/Book1_DS_ML/Book1_DS_ML_Part03.md), question 40**
  - Q40: Implement precision, recall, F1 and a precision-recall curve from scratch in NumPy

**2. Then on the sites**

1. **Deep-ML 18:** [Implement K-Fold Cross-Validation](https://www.deep-ml.com/problems/18) · medium · index lists for each fold
2. **Deep-ML 77:** [Calculate Performance Metrics for a Classification Model](https://www.deep-ml.com/problems/77) · medium · all the scores in one function

**If time is left**

- **Deep-ML 833:** [Macro F1 Score for Multi-Class Classification](https://www.deep-ml.com/problems/833) · medium · averaging over classes

## ML from scratch session 2: Linear regression

**Length:** 45 min · **When:** must do before you apply

**Topics:** Normal equation; gradient descent; learning rate; R squared.

**1. Your book first**

- **Practice set, question 14**, write the code yourself, then open the answer:
  - 14: [Linear regression](../interview_practice/04_ML_from_scratch.md#linear-regression)
- **[Book 1, Part 1](../../interviews/Book1_DS_ML/Book1_DS_ML_Part01.md), questions 16, 11**
  - Q16: Implement linear regression from scratch in NumPy
  - Q11: Explain gradient descent

**2. Then on the sites**

1. **Deep-ML 14:** [Linear Regression Using Normal Equation](https://www.deep-ml.com/problems/14) · easy · closed form
2. **Deep-ML 15:** [Linear Regression Using Gradient Descent](https://www.deep-ml.com/problems/15) · easy · the loop

**If time is left**

- **Deep-ML 69:** [Calculate R-squared for Regression Analysis](https://www.deep-ml.com/problems/69) · easy · scoring a regression

## ML from scratch session 3: Logistic regression, with the maths

**Length:** 45 min · **When:** must do before you apply

**Topics:** Sigmoid; log loss; deriving the gradient aloud; clipping.

**1. Your book first**

- **[Book 1, Part 2](../../interviews/Book1_DS_ML/Book1_DS_ML_Part02.md), question 5**
  - Q5: Derive the logistic regression loss
- **[Book 1, Part 1](../../interviews/Book1_DS_ML/Book1_DS_ML_Part01.md), question 12**
  - Q12: Implement logistic regression from scratch with gradient descent
- **Practice set, question 16**, write the code yourself, then open the answer:
  - 16: [Logistic regression](../interview_practice/04_ML_from_scratch.md#logistic-regression)

**2. Then on the sites**

1. **Deep-ML 106:** [Train Logistic Regression with Gradient Descent](https://www.deep-ml.com/problems/106) · hard · training loop with loss

**If time is left**

- **Deep-ML 263:** [Implement Binary Cross-Entropy Loss](https://www.deep-ml.com/problems/263) · easy · loss alone, with safe logs
- **Deep-ML 105:** [Train Softmax Regression with Gradient Descent](https://www.deep-ml.com/problems/105) · hard · more than two classes

## ML from scratch session 4: K-means and nearest neighbours

**Length:** 60 min · **When:** must do before you apply

**Topics:** Assign and update; empty clusters; choosing k; distances without loops.

**1. Your book first**

- **Practice set, questions 23, 15**, write the code yourself, then open the answer:
  - 23: [K-means](../interview_practice/04_ML_from_scratch.md#kmeans)
  - 15: [k-nearest neighbours](../interview_practice/04_ML_from_scratch.md#knn)
- **[Book 1, Part 1](../../interviews/Book1_DS_ML/Book1_DS_ML_Part01.md), questions 13, 27**
  - Q13: Implement k-means from scratch in NumPy
  - Q27: Implement k-nearest neighbours from scratch

**2. Then on the sites**

1. **StrataScratch 10721:** [K-Means Clustering From Scratch](https://platform.stratascratch.com/ml-coding/10721-k-means-clustering-from-scratch) · medium · all steps, with the site's tests · Company: Google DeepMind and others (StrataScratch's label)
2. **Deep-ML 173:** [Implement K-Nearest Neighbors](https://www.deep-ml.com/problems/173) · medium · closest points

**If time is left**

- **Deep-ML 362:** [Implement K-Means++ Initialization](https://www.deep-ml.com/problems/362) · medium · better starting points

## ML from scratch session 5: ROC-AUC and precision-recall

**Length:** 60 min · **When:** must do before you apply

**Topics:** AUC from ranks; tied scores; average precision; when each one misleads.

**1. Your book first**

- **Practice set, questions 10, 11**, write the code yourself, then open the answer:
  - 10: [ROC-AUC from ranks](../interview_practice/04_ML_from_scratch.md#roc-auc)
  - 11: [Precision-recall curve and average precision](../interview_practice/04_ML_from_scratch.md#pr-curve)
- **[Book 1, Part 12](../../interviews/Book1_DS_ML/Book1_DS_ML_Part12.md), question 16**
  - Q16: Implement AUC-ROC and average precision from scratch in NumPy

**2. Then on the sites**

1. **Deep-ML 277:** [Calculate AUC (Area Under ROC Curve)](https://www.deep-ml.com/problems/277) · medium · area under the curve
2. **Deep-ML 278:** [Implement Precision-Recall Curve](https://www.deep-ml.com/problems/278) · precision against recall

**If time is left**

- **Deep-ML 276:** [Implement ROC Curve Calculation](https://www.deep-ml.com/problems/276) · medium · points of the curve

## ML from scratch session 6: Decision tree

**Length:** 75 min · **When:** must do before you apply

**Topics:** Gini and entropy; best split; recursion and stopping; prediction.

**1. Your book first**

- **[Book 1, Part 4](../../interviews/Book1_DS_ML/Book1_DS_ML_Part04.md), question 38**
  - Q38: Implement a best-split finder
- **Practice set, question 20**, write the code yourself, then open the answer:
  - 20: [Decision tree with Gini](../interview_practice/04_ML_from_scratch.md#decision-tree)

**2. Then on the sites**

1. **Deep-ML 64:** [Implement Gini Impurity Calculation for a Set of Classes](https://www.deep-ml.com/problems/64) · easy · impurity of one node
2. **Deep-ML 138:** [Find the Best Gini-Based Split for a Binary Decision Tree](https://www.deep-ml.com/problems/138) · medium · best split of a column
3. **Deep-ML 20:** [Decision Tree Learning](https://www.deep-ml.com/problems/20) · hard · hard: the whole tree

**If time is left**

- **Deep-ML 286:** [Implement Decision Tree for Regression](https://www.deep-ml.com/problems/286) · medium · a tree that predicts a number

## ML from scratch session 7: From raw table to scored model

**Length:** 45 min · **When:** must do before you apply

**Topics:** Clean, split, encode, fit and score in one hour; leakage checks; a baseline first.

**1. Your book first**

- **Practice set, question 35**, write the code yourself, then open the answer:
  - 35: [From raw table to evaluated model](../interview_practice/04_ML_from_scratch.md#sklearn-pipeline)
- **[Book 1, Part 12](../../interviews/Book1_DS_ML/Book1_DS_ML_Part12.md), questions 7, 10**
  - Q7: Build an sklearn Pipeline with ColumnTransformer
  - Q10: A model shows 99% test accuracy

**2. Then on the sites**

1. **Deep-ML 1359:** [Detect Target Leakage in a Feature Matrix](https://www.deep-ml.com/problems/1359) · medium · columns that give the answer away

**If time is left**

- **Practice set 36:** [A model with only pandas and NumPy](../interview_practice/04_ML_from_scratch.md#only-pandas-numpy) · hard

## ML from scratch session 8: Random forest and boosting

**Length:** 90 min · **When:** for the long-term plan

**Topics:** Bootstrap samples; random columns; fitting the errors; learning rate.

**1. Your book first**

- **Practice set, questions 21, 22**, write the code yourself, then open the answer:
  - 21: [Random forest](../interview_practice/04_ML_from_scratch.md#random-forest)
  - 22: [Gradient boosting for regression](../interview_practice/04_ML_from_scratch.md#gradient-boosting)
- **[Book 1, Part 4](../../interviews/Book1_DS_ML/Book1_DS_ML_Part04.md), questions 45, 40**
  - Q45: Implement a Random Forest from scratch
  - Q40: Implement gradient boosting regression from scratch

**2. Then on the sites**

1. **Deep-ML 807:** [Random Forest Fit from Scratch](https://www.deep-ml.com/problems/807) · medium · the whole forest
2. **Deep-ML 344:** [Implement Gradient Boosting Regressor Step](https://www.deep-ml.com/problems/344) · medium · one boosting step

**If time is left**

- **Deep-ML 347:** [XGBoost Objective Function Calculation](https://www.deep-ml.com/problems/347) · medium · the XGBoost score of a split

## ML from scratch session 9: Ridge, lasso and optimisers

**Length:** 60 min · **When:** for the long-term plan

**Topics:** Penalties; soft threshold; momentum and Adam; checking a gradient.

**1. Your book first**

- **Practice set, question 17**, write the code yourself, then open the answer:
  - 17: [Ridge and lasso regression](../interview_practice/04_ML_from_scratch.md#ridge-lasso)
- **[Book 1, Part 2](../../interviews/Book1_DS_ML/Book1_DS_ML_Part02.md), question 31**
  - Q31: Why does Ridge fix the singular XtX problem
- **[Book 1, Part 1](../../interviews/Book1_DS_ML/Book1_DS_ML_Part01.md), question 35**
  - Q35: Write a gradient check

**2. Then on the sites**

1. **Deep-ML 50:** [Implement Lasso Regression using ISTA](https://www.deep-ml.com/problems/50) · medium · lasso
2. **Deep-ML 47:** [Implement Gradient Descent Variants with MSE Loss](https://www.deep-ml.com/problems/47) · medium · batch, single and mini-batch

**If time is left**

- **Deep-ML 49:** [Implement Adam Optimization Algorithm](https://www.deep-ml.com/problems/49) · medium · steps that adapt to each weight

## ML from scratch session 10: Naive Bayes and PCA

**Length:** 75 min · **When:** for the long-term plan

**Topics:** Bayes with logs; smoothing; covariance and eigenvectors; variance kept.

**1. Your book first**

- **Practice set, questions 18, 24**, write the code yourself, then open the answer:
  - 18: [Naive Bayes](../interview_practice/04_ML_from_scratch.md#naive-bayes)
  - 24: [PCA](../interview_practice/04_ML_from_scratch.md#pca)
- **[Book 1, Part 1](../../interviews/Book1_DS_ML/Book1_DS_ML_Part01.md), question 23**
  - Q23: Tell me conditional probability and Bayes' rule, then explain how Naive Bayes …
- **[Book 1, Part 5](../../interviews/Book1_DS_ML/Book1_DS_ML_Part05.md), question 32**
  - Q32: Implement PCA from scratch in NumPy and verify it against sklearn

**2. Then on the sites**

1. **Deep-ML 261:** [Gaussian Naive Bayes Classifier](https://www.deep-ml.com/problems/261) · medium · normal curves for each class
2. **Deep-ML 19:** [Principal Component Analysis (PCA) Implementation](https://www.deep-ml.com/problems/19) · medium · components from the covariance

**If time is left**

- **Deep-ML 350:** [Calculate Explained Variance Ratio for PCA](https://www.deep-ml.com/problems/350) · medium · how much each component keeps

## ML from scratch session 11: Sampling and simulation

**Length:** 90 min · **When:** for the long-term plan

**Topics:** Fair results from an unfair coin; sampling a stream; a loaded die; bootstrap intervals.

**1. Your book first**

- **Practice set, questions 25, 26, 27, 12**, write the code yourself, then open the answer:
  - 25: [Is this coin fair? Test it by simulation](../interview_practice/04_ML_from_scratch.md#coin-pvalue)
  - 26: [Sample k items from an endless stream](../interview_practice/04_ML_from_scratch.md#reservoir)
  - 27: [Draw from a loaded die](../interview_practice/04_ML_from_scratch.md#weighted-sampling)
  - 12: [Percentage RMSE with a bootstrap interval](../interview_practice/04_ML_from_scratch.md#bootstrap-ci)
- **[Book 1, Part 12](../../interviews/Book1_DS_ML/Book1_DS_ML_Part12.md), question 51**
  - Q51: Implement a non-parametric bootstrap confidence interval for a metric

**2. Then on the sites**

1. **LeetCode 470:** [Implement Rand10() Using Rand7()](https://leetcode.com/problems/implement-rand10-using-rand7/) · medium · a fair 1 to 10 from a fair 1 to 7
2. **LeetCode 398:** [Random Pick Index](https://leetcode.com/problems/random-pick-index/) · medium · a fair pick from a stream

**If time is left**

- **Practice set 28:** [Random points in a circle](../interview_practice/04_ML_from_scratch.md#disk) · medium
- **Practice set 30:** [Turn a density curve into a cumulative curve](../interview_practice/04_ML_from_scratch.md#pdf-cdf) · medium

## ML from scratch session 12: Text and a small neural network

**Length:** 90 min · **When:** for the long-term plan

**Topics:** TF-IDF search; next-word model; forward and backward pass by hand.

**1. Your book first**

- **Practice set, questions 31, 32, 33**, write the code yourself, then open the answer:
  - 31: [Next-word predictor](../interview_practice/04_ML_from_scratch.md#next-word)
  - 32: [TF-IDF and document search](../interview_practice/04_ML_from_scratch.md#tfidf)
  - 33: [Neural network with one hidden layer](../interview_practice/04_ML_from_scratch.md#two-layer-net)
- **[Book 1, Part 8](../../interviews/Book1_DS_ML/Book1_DS_ML_Part08.md), questions 42, 43**
  - Q42: Implement a 2-layer MLP with forward and backward pass in NumPy
  - Q43: Derive the gradient of softmax followed by cross-entropy with respect to the logits

**2. Then on the sites**

1. **Deep-ML 60:** [Implement TF-IDF (Term Frequency-Inverse Document Frequency)](https://www.deep-ml.com/problems/60) · medium · word weights
2. **Deep-ML 25:** [Single Neuron with Backpropagation](https://www.deep-ml.com/problems/25) · medium · one neuron, forward and back

**If time is left**

- **Deep-ML 1076:** [Backpropagation Gradients for a Dense Layer](https://www.deep-ml.com/problems/1076) · gradients of one layer

## ML from scratch session 13: Attention

**Length:** 75 min · **When:** for the long-term plan

**Topics:** Query, key and value; masking; several heads; shapes at every step.

**1. Your book first**

- **Practice set, question 34**, write the code yourself, then open the answer:
  - 34: [Self-attention with a mask, then multi-head](../interview_practice/04_ML_from_scratch.md#attention)

**2. Then on the sites**

1. **Deep-ML 53:** [Implement Self-Attention Mechanism](https://www.deep-ml.com/problems/53) · medium · one head
2. **Deep-ML 107:** [Implement Masked Self-Attention](https://www.deep-ml.com/problems/107) · medium · no looking ahead
3. **Deep-ML 94:** [Implement Multi-Head Attention](https://www.deep-ml.com/problems/94) · hard · several heads

**If time is left**

- **StrataScratch 10738:** [KV Cache for Incremental Decoding](https://platform.stratascratch.com/ml-coding/10738-kv-cache-for-incremental-decoding) · medium · reusing earlier work when a model writes · Company: Perplexity and others (StrataScratch's label)
