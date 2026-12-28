# NumPy sessions

Only four sessions, because interviews rarely test NumPy alone. It comes up inside pandas rounds and when you write a model from scratch.

[How to use these sessions, and the order to follow](README.md)

| Session | Topic | Length | When |
| --- | --- | --- | --- |
| [1](#numpy-session-1-arrays-slices-and-masks) | Arrays, slices and masks | 60 min | Must do before you apply |
| [2](#numpy-session-2-broadcasting-and-no-loops) | Broadcasting and no loops | 60 min | Must do before you apply |
| [3](#numpy-session-3-sorting-counting-and-windows) | Sorting, counting and windows | 60 min | Must do before you apply |
| [4](#numpy-session-4-distances-matrices-and-stable-maths) | Distances, matrices and stable maths | 60 min | Must do before you apply |

## NumPy session 1: Arrays, slices and masks

**Length:** 60 min · **When:** must do before you apply

**Topics:** Lists against arrays; shape and type; axis; masks with several conditions; views and copies.

**1. Your book first**

- **[Python and pandas book, Part 3](../../Interview_DA/Book03_Python_Pandas/Book03_Part03.md), questions 1, 4, 7, 13, 14**
  - Q1: What is the difference between a Python list and a NumPy array
  - Q4: What does the axis parameter mean in NumPy
  - Q7: How do you select elements from a 1D and a 2D NumPy array using indexing and slicing
  - Q13: What is the difference between a view and a copy in NumPy
  - Q14: How do you combine multiple conditions on a NumPy array

**2. Then on the sites**

1. **NumPy 100, 6, 9, 10, 15, 19 and 25:** [100 numpy exercises](https://github.com/rougier/numpy-100/blob/master/100_Numpy_exercises.md)
2. **HackerRank:** [Min and Max](https://www.hackerrank.com/challenges/np-min-and-max/problem) · easy · working along an axis

**If time is left**

- **HackerRank:** [Concatenate](https://www.hackerrank.com/challenges/np-concatenate/problem) · easy · joining arrays

## NumPy session 2: Broadcasting and no loops

**Length:** 60 min · **When:** must do before you apply

**Topics:** How shapes match; column averages; scaling; polar and pairwise maths.

**1. Your book first**

- **[Python and pandas book, Part 3](../../Interview_DA/Book03_Python_Pandas/Book03_Part03.md), questions 3, 12**
  - Q3: What is vectorization in NumPy
  - Q12: What is broadcasting in NumPy
- **[Book 1, Part 1](../../interviews/Book1_DS_ML/Book1_DS_ML_Part01.md), question 31**
  - Q31: Why does vectorised NumPy beat Python loops
- **Practice set, questions 1, 2**, write the code yourself, then open the answer:
  - 1: [Standardise columns](../interview_practice/04_ML_from_scratch.md#np-standardise)
  - 2: [Random matrix with columns that sum to 1](../interview_practice/04_ML_from_scratch.md#np-binomial-normalise)

**2. Then on the sites**

1. **NumPy 100, 44, 47, 52 and 58:** [100 numpy exercises](https://github.com/rougier/numpy-100/blob/master/100_Numpy_exercises.md)
2. **HackerRank:** [Dot and Cross](https://www.hackerrank.com/challenges/np-dot-and-cross/problem) · easy · matrix product

**If time is left**

- **NumPy 100, 71:** [100 numpy exercises](https://github.com/rougier/numpy-100/blob/master/100_Numpy_exercises.md)

## NumPy session 3: Sorting, counting and windows

**Length:** 60 min · **When:** must do before you apply

**Topics:** argsort; unique with counts; group sums without pandas; running totals and moving averages.

**1. Your book first**

- **[Python and pandas book, Part 3](../../Interview_DA/Book03_Python_Pandas/Book03_Part03.md), questions 16, 20, 27**
  - Q16: Write code to find the unique values in a NumPy array and how many times each appears
  - Q20: How do you sort a NumPy array
  - Q27: How do you calculate a running total and the difference between consecutive …
- **Practice set, questions 3, 4**, write the code yourself, then open the answer:
  - 3: [Moving average without a loop](../interview_practice/04_ML_from_scratch.md#np-moving-average)
  - 4: [Group averages without pandas](../interview_practice/04_ML_from_scratch.md#np-group-mean)

**2. Then on the sites**

1. **NumPy 100, 59, 64, 83, 89 and 96:** [100 numpy exercises](https://github.com/rougier/numpy-100/blob/master/100_Numpy_exercises.md)

**If time is left**

- **NumPy 100, 87:** [100 numpy exercises](https://github.com/rougier/numpy-100/blob/master/100_Numpy_exercises.md)

## NumPy session 4: Distances, matrices and stable maths

**Length:** 60 min · **When:** must do before you apply

**Topics:** All-pairs distance; cosine similarity; softmax that doesn't overflow; solving equations.

**1. Your book first**

- **[Book 1, Part 12](../../interviews/Book1_DS_ML/Book1_DS_ML_Part12.md), questions 20, 37**
  - Q20: Compute the pairwise Euclidean distance matrix and k-NN predictions for 10k x …
  - Q37: Implement numerically stable softmax, log-softmax and cross-entropy in NumPy
- **Practice set, questions 5, 6**, write the code yourself, then open the answer:
  - 5: [Distances and cosine similarity between all pairs](../interview_practice/04_ML_from_scratch.md#np-pairwise)
  - 6: [Stable softmax and cross-entropy](../interview_practice/04_ML_from_scratch.md#np-softmax)

**2. Then on the sites**

1. **StrataScratch 10751:** [Numerically Stable Softmax](https://platform.stratascratch.com/ml-coding/10751-numerically-stable-softmax) · easy · your softmax from the practice set, now against the site's tests · Company: Mistral AI and others (StrataScratch's label)
2. **Deep-ML 10:** [Calculate Covariance Matrix](https://www.deep-ml.com/problems/10) · easy · covariance from first principles
3. **HackerRank:** [Linear Algebra](https://www.hackerrank.com/challenges/np-linear-algebra/problem) · easy · determinant

**If time is left**

- **Practice set 7:** [2D convolution](../interview_practice/04_ML_from_scratch.md#np-conv2d) · hard
