# DSA basics, theory first

Six short lessons for someone new to DSA, **between 21 January and 22 March 2027**, before you start applying. Each one has two parts, on two different days:

- **Lesson**, 45 minutes: the theory. You read, and you write no code yet.
- **Practice**, 45 minutes: a few easy questions on that same topic.

They are extra to the order to follow, so do one part about every five days. Some companies give an easy coding test, and this is enough for that. Medium questions come later, in [DSA for later](07_DSA_for_later.md).

Your [DSA book](../../interviews/Book5_DSA) is questions and answers, so it doesn't teach a topic from zero. The theory comes from *Problem Solving with Algorithms and Data Structures using Python*, a free online book you can read without signing in, and from two pages of the Tech Interview Handbook. Each lesson then shows you one or two worked answers in your own book.

[How to use these sessions](README.md)

| Part | Topic | Length | Suggested dates, 2027 |
| --- | --- | --- | --- |
| [Lesson 1](#dsa-basics-lesson-1-lists-and-what-a-piece-of-code-costs) | Lists, and what a piece of code costs | 45 min | 21 to 30 January |
| [Practice 1](#dsa-basics-practice-1-lists-and-what-a-piece-of-code-costs) | Lists, and what a piece of code costs | 45 min | The same dates, another day |
| [Lesson 2](#dsa-basics-lesson-2-dictionaries-and-sets) | Dictionaries and sets | 45 min | 31 January to 9 February |
| [Practice 2](#dsa-basics-practice-2-dictionaries-and-sets) | Dictionaries and sets | 45 min | The same dates, another day |
| [Lesson 3](#dsa-basics-lesson-3-strings) | Strings | 45 min | 10 to 19 February |
| [Practice 3](#dsa-basics-practice-3-strings) | Strings | 45 min | The same dates, another day |
| [Lesson 4](#dsa-basics-lesson-4-two-pointers-and-sliding-window) | Two pointers and sliding window | 45 min | 20 February to 1 March |
| [Practice 4](#dsa-basics-practice-4-two-pointers-and-sliding-window) | Two pointers and sliding window | 45 min | The same dates, another day |
| [Lesson 5](#dsa-basics-lesson-5-stacks-and-queues) | Stacks and queues | 45 min | 2 to 11 March |
| [Practice 5](#dsa-basics-practice-5-stacks-and-queues) | Stacks and queues | 45 min | The same dates, another day |
| [Lesson 6](#dsa-basics-lesson-6-binary-search) | Binary search | 45 min | 12 to 22 March |
| [Practice 6](#dsa-basics-practice-6-binary-search) | Binary search | 45 min | The same dates, another day |

## DSA basics lesson 1: Lists, and what a piece of code costs

**Length:** 45 min · **When:** 21 to 30 January

**Topics:** What Big O means; steps that grow with the data; one loop against a loop inside a loop; which list operations are slow.

**1. Read**

- [2.3 Big O Notation](https://runestone.academy/ns/books/published/pythonds3/AlgorithmAnalysis/BigONotation.html): what O(1), O(log n), O(n) and O(n²) mean
- [2.6 Lists](https://runestone.academy/ns/books/published/pythonds3/AlgorithmAnalysis/Lists.html): which Python list operations are fast and which are slow

**2. See it used in your book:** [Book 5, Part 1](../../interviews/Book5_DSA/Book5_DSA_Part01.md), question 14

- Q14: Missing number

Read the answer and follow the dry run by hand. Don't write code yet.

**3. Say it in your own words:** Why is `pop(0)` slow and `pop()` fast? If you can't answer yet, ask Claude to explain it with a small example.

## DSA basics practice 1: Lists, and what a piece of code costs

**Length:** 45 min · **When:** a day or two after the lesson

**1. Your book first:** close it, and try the lesson's question from memory. Where the same one is on LeetCode below, write it there.

**2. Then on the sites**

1. **LeetCode 1480:** [Running Sum of 1d Array](https://leetcode.com/problems/running-sum-of-1d-array/) · easy · each value plus everything before it
2. **LeetCode 412:** [Fizz Buzz](https://leetcode.com/problems/fizz-buzz/) · easy · print 1 to n, replacing multiples of 3, 5 and both with words · Reported: [Uber, data scientist](https://prachub.com/companies/uber/positions/data-scientist/categories/coding-and-algorithms) · [answer 4](../interview_practice/01_DSA.md#fizz-buzz)
3. **LeetCode 485:** [Max Consecutive Ones](https://leetcode.com/problems/max-consecutive-ones/) · easy · the longest run of ones
4. **LeetCode 268:** [Missing Number](https://leetcode.com/problems/missing-number/) · easy · one number from 0 to n is missing. Find it · [answer 7](../interview_practice/01_DSA.md#missing-number)

## DSA basics lesson 2: Dictionaries and sets

**Length:** 45 min · **When:** 31 January to 9 February

**Topics:** Finding something in one step; counting with a dictionary; trading memory for speed.

**1. Read**

- [2.7 Dictionaries](https://runestone.academy/ns/books/published/pythonds3/AlgorithmAnalysis/Dictionaries.html): why looking up a key doesn't slow down as the data grows
- [5.5 Hashing](https://runestone.academy/ns/books/published/pythonds3/SortSearch/Hashing.html): how it works inside. Read the start, and leave the part on collisions for later

**2. See it used in your book:** [Book 5, Part 1](../../interviews/Book5_DSA/Book5_DSA_Part01.md), questions 8, 1

- Q8: Contains duplicate
- Q1: Two Sum. Given nums and an integer target, return the indices

Read the answer and follow the dry run by hand. Don't write code yet.

**3. Say it in your own words:** Why is checking a list slower than checking a set? If you can't answer yet, ask Claude to explain it with a small example.

## DSA basics practice 2: Dictionaries and sets

**Length:** 45 min · **When:** a day or two after the lesson

**1. Your book first:** close it, and try the lesson's questions from memory. Where the same one is on LeetCode below, write it there.

**2. Then on the sites**

1. **LeetCode 217:** [Contains Duplicate](https://leetcode.com/problems/contains-duplicate/) · easy · say whether any number appears more than once · [answer 2](../interview_practice/01_DSA.md#contains-duplicate)
2. **LeetCode 242:** [Valid Anagram](https://leetcode.com/problems/valid-anagram/) · easy · check whether two words use exactly the same letters · Reported: [Google, data scientist](https://prachub.com/companies/google/positions/data-scientist/categories/coding-and-algorithms); [Uber, data scientist](https://prachub.com/companies/uber/positions/data-scientist/categories/coding-and-algorithms) · [answer 3](../interview_practice/01_DSA.md#valid-anagram)
3. **LeetCode 1:** [Two Sum](https://leetcode.com/problems/two-sum/) · easy · find the positions of two numbers that add up to a target · Reported: [Amazon, data scientist](https://prachub.com/companies/amazon/positions/data-scientist/categories/coding-and-algorithms); [Zepto, data scientist 2, Bengaluru, posted January 2025](https://medium.com/@sajit9285/my-data-scientist-2-interview-experience-at-zepto-efe79364b732) (asked as pairs whose sum is a power of 3) · [answer 1](../interview_practice/01_DSA.md#two-sum)

**If time is left**

- **LeetCode 387:** [First Unique Character in a String](https://leetcode.com/problems/first-unique-character-in-a-string/) · easy · counting, then a second pass

## DSA basics lesson 3: Strings

**Length:** 45 min · **When:** 10 to 19 February

**Topics:** Reading character by character; why joining beats adding; comparing and counting letters.

**1. Read**

- [2.4 An Anagram Detection Example](https://runestone.academy/ns/books/published/pythonds3/AlgorithmAnalysis/AnAnagramDetectionExample.html): one string problem solved four ways, from slow to fast
- [String cheatsheet](https://www.techinterviewhandbook.org/algorithms/string/): what each string operation costs, and the odd cases to test

**2. See it used in your book:** [Book 5, Part 3](../../interviews/Book5_DSA/Book5_DSA_Part03.md), questions 2, 5

- Q2: String building and immutability in Python
- Q5: Longest common prefix

Read the answer and follow the dry run by hand. Don't write code yet.

**3. Say it in your own words:** What happens in memory when you add one letter to a string? If you can't answer yet, ask Claude to explain it with a small example.

## DSA basics practice 3: Strings

**Length:** 45 min · **When:** a day or two after the lesson

**1. Your book first:** close it, and try the lesson's questions from memory. Where the same one is on LeetCode below, write it there.

**2. Then on the sites**

1. **LeetCode 58:** [Length of Last Word](https://leetcode.com/problems/length-of-last-word/) · easy · reading a string from the end
2. **LeetCode 14:** [Longest Common Prefix](https://leetcode.com/problems/longest-common-prefix/) · easy · comparing position by position
3. **LeetCode 13:** [Roman to Integer](https://leetcode.com/problems/roman-to-integer/) · easy · a dictionary of letters, and one look ahead

## DSA basics lesson 4: Two pointers and sliding window

**Length:** 45 min · **When:** 20 February to 1 March

**Topics:** Walking from both ends; a slow and a fast pointer; keeping the best so far in one pass.

**1. Read**

- [Array cheatsheet](https://www.techinterviewhandbook.org/algorithms/array/): read the parts on two pointers and sliding window

**2. See it used in your book:** [Book 5, Part 2](../../interviews/Book5_DSA/Book5_DSA_Part02.md), questions 5, 2

- Q5: Valid palindrome
- Q2: Best time to buy and sell stock once

Read the answer and follow the dry run by hand. Don't write code yet.

**3. Say it in your own words:** How do two pointers save you the second loop? If you can't answer yet, ask Claude to explain it with a small example.

## DSA basics practice 4: Two pointers and sliding window

**Length:** 45 min · **When:** a day or two after the lesson

**1. Your book first:** close it, and try the lesson's questions from memory. Where the same one is on LeetCode below, write it there.

**2. Then on the sites**

1. **LeetCode 125:** [Valid Palindrome](https://leetcode.com/problems/valid-palindrome/) · easy · check whether a sentence reads the same backwards, ignoring punctuation and case · [answer 15](../interview_practice/01_DSA.md#valid-palindrome)
2. **LeetCode 283:** [Move Zeroes](https://leetcode.com/problems/move-zeroes/) · easy · push all zeros to the end in place, keeping the other numbers in order · Reported: [Uber, data scientist](https://prachub.com/companies/uber/positions/data-scientist/categories/coding-and-algorithms) (asked as moving zeros to the front) · [answer 5](../interview_practice/01_DSA.md#move-zeroes)
3. **LeetCode 121:** [Best Time to Buy and Sell Stock](https://leetcode.com/problems/best-time-to-buy-and-sell-stock/) · easy · buy on one day and sell on a later day for the best profit · Reported: [Swiggy, data scientist 1, 2025](https://leetcode.com/discuss/post/6740564/swiggy-data-scientist-1-interview-by-kus-uba1/); [Tiger Analytics, analyst and data science track](https://interviewquestions.app/tiger-analytics/interview-experience/); [Amazon, data scientist](https://prachub.com/companies/amazon/positions/data-scientist/categories/coding-and-algorithms) · [answer 22](../interview_practice/01_DSA.md#best-time-to-buy-and-sell-stock)

## DSA basics lesson 5: Stacks and queues

**Length:** 45 min · **When:** 2 to 11 March

**Topics:** Last in, first out; first in, first out; what each is used for; `list` and `deque` in Python.

**1. Read**

- [3.3 Stacks](https://runestone.academy/ns/books/published/pythonds3/BasicDS/WhatisaStack.html): the idea, with everyday examples
- [3.10 Queues](https://runestone.academy/ns/books/published/pythonds3/BasicDS/WhatIsaQueue.html): the idea, with everyday examples

**2. See it used in your book:** [Book 5, Part 4](../../interviews/Book5_DSA/Book5_DSA_Part04.md), questions 1, 7

- Q1: Valid parentheses
- Q7: Python list versus collections

Read the answer and follow the dry run by hand. Don't write code yet.

**3. Say it in your own words:** Which one would you use for an undo button, and why? If you can't answer yet, ask Claude to explain it with a small example.

## DSA basics practice 5: Stacks and queues

**Length:** 45 min · **When:** a day or two after the lesson

**1. Your book first:** close it, and try the lesson's questions from memory. Where the same one is on LeetCode below, write it there.

**2. Then on the sites**

1. **LeetCode 20:** [Valid Parentheses](https://leetcode.com/problems/valid-parentheses/) · easy · check whether every bracket is closed in the right order · Reported: [Amazon, applied scientist](https://igotanoffer.com/en/advice/amazon-applied-scientist-interview) · [answer 28](../interview_practice/01_DSA.md#valid-parentheses)
2. **LeetCode 232:** [Implement Queue using Stacks](https://leetcode.com/problems/implement-queue-using-stacks/) · easy · one stack to put in, one to take out

## DSA basics lesson 6: Binary search

**Length:** 45 min · **When:** 12 to 22 March

**Topics:** Halving a sorted list; the loop and where it stops; the position where a value belongs.

**1. Read**

- [5.4 The Binary Search](https://runestone.academy/ns/books/published/pythonds3/SortSearch/TheBinarySearch.html): the idea, and why a million items take about 20 steps

**2. See it used in your book:** [Book 5, Part 5](../../interviews/Book5_DSA/Book5_DSA_Part05.md), questions 1, 7

- Q1: Classic binary search
- Q7: Search insert position

Read the answer and follow the dry run by hand. Don't write code yet.

**3. Say it in your own words:** What must be true of the list before you can use it? If you can't answer yet, ask Claude to explain it with a small example.

## DSA basics practice 6: Binary search

**Length:** 45 min · **When:** a day or two after the lesson

**1. Your book first:** close it, and try the lesson's questions from memory. Where the same one is on LeetCode below, write it there.

**2. Then on the sites**

1. **LeetCode 704:** [Binary Search](https://leetcode.com/problems/binary-search/) · easy · find a value in a sorted list · [answer 33](../interview_practice/01_DSA.md#binary-search)
2. **LeetCode 35:** [Search Insert Position](https://leetcode.com/problems/search-insert-position/) · easy · find a value in a sorted list, or the position where it should go · Reported: [Amazon, data scientist](https://prachub.com/companies/amazon/positions/data-scientist/categories/coding-and-algorithms) · [answer 34](../interview_practice/01_DSA.md#search-insert-position)
