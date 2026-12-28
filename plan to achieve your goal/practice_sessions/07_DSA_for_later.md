# DSA sessions, for later

**For the long-term plan, not for now.** Start here only after the six [DSA basics](06_DSA_basics.md) lessons, and once the [long-term job plan](../data_science_job_plan.md) is your main plan. They are not in the order to follow. Easy, then medium, with no hard questions. For most questions, read the idea in your [book](../../interviews/Book5_DSA), close it, then write the code on the site.

| Session | Topic | Length | When |
| --- | --- | --- | --- |
| [1](#dsa-session-1-counting-and-grouping) | Counting and grouping | 75 min | Long-term plan |
| [2](#dsa-session-2-prefix-sums) | Prefix sums | 45 min | Long-term plan |
| [3](#dsa-session-3-two-pointers-1) | Two pointers 1 | 45 min | Long-term plan |
| [4](#dsa-session-4-two-pointers-2) | Two pointers 2 | 45 min | Long-term plan |
| [5](#dsa-session-5-sliding-window-1) | Sliding window 1 | 45 min | Long-term plan |
| [6](#dsa-session-6-sliding-window-2) | Sliding window 2 | 45 min | Long-term plan |
| [7](#dsa-session-7-strings) | Strings | 45 min | Long-term plan |
| [8](#dsa-session-8-stacks-and-queues) | Stacks and queues | 45 min | Long-term plan |
| [9](#dsa-session-9-stacks-that-stay-in-order) | Stacks that stay in order | 45 min | Long-term plan |
| [10](#dsa-session-10-binary-search-1) | Binary search 1 | 45 min | Long-term plan |
| [11](#dsa-session-11-binary-search-2) | Binary search 2 | 60 min | Long-term plan |
| [12](#dsa-session-12-linked-lists-1) | Linked lists 1 | 45 min | Long-term plan |
| [13](#dsa-session-13-linked-lists-2) | Linked lists 2 | 45 min | Long-term plan |
| [14](#dsa-session-14-trees-1-depth-first) | Trees 1: depth first | 45 min | Long-term plan |
| [15](#dsa-session-15-trees-2-level-by-level-and-search-trees) | Trees 2: level by level, and search trees | 45 min | Long-term plan |
| [16](#dsa-session-16-trees-3-common-ancestor) | Trees 3: common ancestor | 45 min | Long-term plan |
| [17](#dsa-session-17-heaps-and-top-k) | Heaps and top k | 60 min | Long-term plan |
| [18](#dsa-session-18-intervals) | Intervals | 45 min | Long-term plan |
| [19](#dsa-session-19-greedy-choices) | Greedy choices | 45 min | Long-term plan |
| [20](#dsa-session-20-graphs-1-grids) | Graphs 1: grids | 45 min | Long-term plan |
| [21](#dsa-session-21-graphs-2-connections-order-and-shortest-path) | Graphs 2: connections, order and shortest path | 60 min | Long-term plan |
| [22](#dsa-session-22-dynamic-programming-1-one-line) | Dynamic programming 1: one line | 60 min | Long-term plan |
| [23](#dsa-session-23-dynamic-programming-2-coins-and-sequences) | Dynamic programming 2: coins and sequences | 45 min | Long-term plan |
| [24](#dsa-session-24-dynamic-programming-3-grids-and-two-texts) | Dynamic programming 3: grids and two texts | 60 min | Long-term plan |
| [25](#dsa-session-25-backtracking) | Backtracking | 45 min | Long-term plan |
| [26](#dsa-session-26-matrices) | Matrices | 45 min | Long-term plan |
| [27](#dsa-session-27-random-picks-and-number-theory) | Random picks and number theory | 60 min | Long-term plan |
| [28](#dsa-session-28-design-a-small-class) | Design a small class | 45 min | Long-term plan |
| [29](#dsa-session-29-practical-round-fix-extend-and-check-code) | Practical round: fix, extend and check code | 75 min | Long-term plan |

## DSA session 1: Counting and grouping

**Length:** 75 min · **When:** after the DSA basics

**Topics:** Keys for groups; most frequent; before and after products; majority vote.

**1. Your book first**

- **[Book 5, Part 1](../../interviews/Book5_DSA/Book5_DSA_Part01.md), questions 16, 3, 4, 6, 9**
  - Q16: Python dict and set internals
  - Q3: Group anagrams
  - Q4: Top K frequent elements
  - Q6: Product of array except self
  - Q9: Majority element

**2. Then on the sites**

1. **LeetCode 49:** [Group Anagrams](https://leetcode.com/problems/group-anagrams/) · medium · put words that are anagrams of each other into the same group · [answer 10](../interview_practice/01_DSA.md#group-anagrams)
2. **LeetCode 347:** [Top K Frequent Elements](https://leetcode.com/problems/top-k-frequent-elements/) · medium · return the k values that appear most often · Reported: [Amazon, data scientist](https://prachub.com/companies/amazon/positions/data-scientist/categories/coding-and-algorithms) (asked as ranking word frequencies) · [answer 11](../interview_practice/01_DSA.md#top-k-frequent-elements)
3. **LeetCode 238:** [Product of Array Except Self](https://leetcode.com/problems/product-of-array-except-self/) · medium · for each position, multiply all the other numbers, without using division · Reported: [Microsoft, data scientist](https://prachub.com/companies/microsoft/positions/data-scientist/categories/coding-and-algorithms) · [answer 12](../interview_practice/01_DSA.md#product-of-array-except-self)

**If time is left**

- **LeetCode 169:** [Majority Element](https://leetcode.com/problems/majority-element/) · easy · find the value that fills more than half of the list · Reported: [PayU, data scientist, Bangalore](https://leetcode.com/discuss/post/5674731/PayU-or-Data-Scientist-or-Bangalore-or-Aug-2024-Offer/) · [answer 6](../interview_practice/01_DSA.md#majority-element)

## DSA session 2: Prefix sums

**Length:** 45 min · **When:** after the DSA basics

**Topics:** Running sums; sums between two points; counting ranges with a map.

**1. Your book first**

- **[Book 5, Part 1](../../interviews/Book5_DSA/Book5_DSA_Part01.md), questions 2, 22, 5**
  - Q2: Subarray sum equals k
  - Q22: Contiguous array
  - Q5: Longest consecutive sequence

**2. Then on the sites**

1. **LeetCode 560:** [Subarray Sum Equals K](https://leetcode.com/problems/subarray-sum-equals-k/) · medium · count the continuous stretches whose sum is k · Reported: [Google, data scientist](https://prachub.com/companies/google/positions/data-scientist/categories/coding-and-algorithms) (asked for the longest such stretch) · [answer 13](../interview_practice/01_DSA.md#subarray-sum-equals-k)
2. **LeetCode 724:** [Find Pivot Index](https://leetcode.com/problems/find-pivot-index/) · easy · left sum against right sum

**If time is left**

- **LeetCode 525:** [Contiguous Array](https://leetcode.com/problems/contiguous-array/) · medium · equal numbers of 0 and 1
- **LeetCode 128:** [Longest Consecutive Sequence](https://leetcode.com/problems/longest-consecutive-sequence/) · medium · find the longest run of consecutive values (like 4, 5, 6) in an unsorted list, in linear time · Reported: [FAANG question on DataLemur](https://datalemur.com/questions) · [answer 14](../interview_practice/01_DSA.md#longest-consecutive-sequence)

## DSA session 3: Two pointers 1

**Length:** 45 min · **When:** after the DSA basics

**Topics:** From both ends; slow and fast; merging from the back.

**1. Your book first**

- **[Book 5, Part 2](../../interviews/Book5_DSA/Book5_DSA_Part02.md), questions 3, 15**
  - Q3: Two Sum on a sorted array
  - Q15: Squares of a sorted array
- **[Book 5, Part 1](../../interviews/Book5_DSA/Book5_DSA_Part01.md), questions 10, 25**
  - Q10: Move zeroes. Given a list nums, move every 0 to the end in place while keeping …
  - Q25: Merge sorted array in place

**2. Then on the sites**

1. **LeetCode 88:** [Merge Sorted Array](https://leetcode.com/problems/merge-sorted-array/) · easy · merge two sorted lists into the first one, which has free space at its end · Reported: [Amazon, data scientist](https://prachub.com/companies/amazon/positions/data-scientist/categories/coding-and-algorithms) (asked as merging k sorted streams) · [answer 16](../interview_practice/01_DSA.md#merge-sorted-array)
2. **LeetCode 167:** [Two Sum II - Input Array Is Sorted](https://leetcode.com/problems/two-sum-ii-input-array-is-sorted/) · medium · same as Two Sum, but the list is sorted and you may not use extra memory · Reported: [Amazon, data scientist](https://prachub.com/companies/amazon/positions/data-scientist/categories/coding-and-algorithms) (two-sum variants) · [answer 19](../interview_practice/01_DSA.md#two-sum-ii-input-array-is-sorted)

**If time is left**

- **LeetCode 977:** [Squares of a Sorted Array](https://leetcode.com/problems/squares-of-a-sorted-array/) · easy · return the squares of a sorted list (it can hold negatives) in sorted order · [answer 18](../interview_practice/01_DSA.md#squares-of-a-sorted-array)

## DSA session 4: Two pointers 2

**Length:** 45 min · **When:** after the DSA basics

**Topics:** Sorting first; skipping repeats; which side to move.

**1. Your book first**

- **[Book 5, Part 2](../../interviews/Book5_DSA/Book5_DSA_Part02.md), questions 4, 7, 14**
  - Q4: 3Sum. Given integers nums
  - Q7: Container with most water
  - Q14: Sort colors

**2. Then on the sites**

1. **LeetCode 15:** [3Sum](https://leetcode.com/problems/3sum/) · medium · find all different triples that add up to zero · Reported: [Tiger Analytics, analyst and data science track](https://interviewquestions.app/tiger-analytics/interview-experience/) · [answer 20](../interview_practice/01_DSA.md#3sum)
2. **LeetCode 11:** [Container With Most Water](https://leetcode.com/problems/container-with-most-water/) · medium · pick two vertical lines that hold the most water between them · [answer 21](../interview_practice/01_DSA.md#container-with-most-water)

**If time is left**

- **LeetCode 75:** [Sort Colors](https://leetcode.com/problems/sort-colors/) · medium · three groups in one pass

## DSA session 5: Sliding window 1

**Length:** 45 min · **When:** after the DSA basics

**Topics:** Fixed windows; growing and shrinking; when a window fails.

**1. Your book first**

- **[Book 5, Part 2](../../interviews/Book5_DSA/Book5_DSA_Part02.md), questions 19, 8, 18**
  - Q19: Maximum average of a fixed-size window
  - Q8: Minimum size subarray with sum at least target
  - Q18: Why a window breaks with negatives

**2. Then on the sites**

1. **LeetCode 643:** [Maximum Average Subarray I](https://leetcode.com/problems/maximum-average-subarray-i/) · easy · find the highest average over any k days in a row · Reported: [Amazon, data scientist](https://prachub.com/companies/amazon/positions/data-scientist/categories/coding-and-algorithms) (asked as a 7-day rolling average) · [answer 23](../interview_practice/01_DSA.md#maximum-average-subarray-i)
2. **LeetCode 209:** [Minimum Size Subarray Sum](https://leetcode.com/problems/minimum-size-subarray-sum/) · medium · find the shortest continuous stretch whose sum reaches a target (positive numbers) · [answer 25](../interview_practice/01_DSA.md#minimum-size-subarray-sum)

**If time is left**

- **LeetCode 1004:** [Max Consecutive Ones III](https://leetcode.com/problems/max-consecutive-ones-iii/) · medium · window with a budget

## DSA session 6: Sliding window 2

**Length:** 45 min · **When:** after the DSA basics

**Topics:** Windows with counts; no repeats; at most k changes.

**1. Your book first**

- **[Book 5, Part 2](../../interviews/Book5_DSA/Book5_DSA_Part02.md), questions 1, 10, 12**
  - Q1: Longest substring without repeating characters
  - Q10: Longest repeating character replacement
  - Q12: Permutation in string

**2. Then on the sites**

1. **LeetCode 3:** [Longest Substring Without Repeating Characters](https://leetcode.com/problems/longest-substring-without-repeating-characters/) · medium · find the length of the longest stretch of text with no repeated letter · Reported: [Amazon, data scientist](https://prachub.com/companies/amazon/positions/data-scientist/categories/coding-and-algorithms) · [answer 24](../interview_practice/01_DSA.md#longest-substring-without-repeating-characters)
2. **LeetCode 424:** [Longest Repeating Character Replacement](https://leetcode.com/problems/longest-repeating-character-replacement/) · medium · change at most k letters to get the longest run of one letter · [answer 27](../interview_practice/01_DSA.md#longest-repeating-character-replacement)

**If time is left**

- **LeetCode 2134:** [Minimum Swaps to Group All 1's Together II](https://leetcode.com/problems/minimum-swaps-to-group-all-1s-together-ii/) · medium · window on a circle · Reported: [Amazon, intern](https://leetcode.com/discuss/post/8596937/amazon-interview-experience-31-october-2-klm4/)

## DSA session 7: Strings

**Length:** 45 min · **When:** after the DSA basics

**Topics:** Building text; reading character by character; palindromes; edge cases.

**1. Your book first**

- **[Book 5, Part 3](../../interviews/Book5_DSA/Book5_DSA_Part03.md), questions 6, 1, 3**
  - Q6: String compression in place
  - Q1: Longest palindromic substring
  - Q3: Reverse words in a string

**2. Then on the sites**

1. **LeetCode 443:** [String Compression](https://leetcode.com/problems/string-compression/) · medium · counting runs in place
2. **LeetCode 5:** [Longest Palindromic Substring](https://leetcode.com/problems/longest-palindromic-substring/) · medium · find the longest stretch of text that reads the same both ways · [answer 84](../interview_practice/01_DSA.md#longest-palindromic-substring)

**If time is left**

- **LeetCode 8:** [String to Integer (atoi)](https://leetcode.com/problems/string-to-integer-atoi/) · medium · careful parsing

## DSA session 8: Stacks and queues

**Length:** 45 min · **When:** after the DSA basics

**Topics:** Keeping the minimum; the next larger value; working out a sum on a stack.

**1. Your book first**

- **[Book 5, Part 4](../../interviews/Book5_DSA/Book5_DSA_Part04.md), questions 2, 5, 6, 8**
  - Q2: Min stack. Design a stack with push
  - Q5: Implement a queue using two stacks
  - Q6: Next greater element, subset version
  - Q8: Evaluate reverse Polish notation

**2. Then on the sites**

1. **LeetCode 155:** [Min Stack](https://leetcode.com/problems/min-stack/) · medium · build a stack that can also return its smallest value instantly · Reported: [Microsoft, senior applied scientist, posted April 2026](https://leetcode.com/discuss/post/7791470/microsoft-senior-applied-scientist-l63-i-jvy4/) · [answer 30](../interview_practice/01_DSA.md#min-stack)
2. **LeetCode 496:** [Next Greater Element I](https://leetcode.com/problems/next-greater-element-i/) · easy · for each number, find the first larger number to its right · Reported: [Amazon, applied scientist intern, early 2025](https://leetcode.com/discuss/post/6975358/) · [answer 29](../interview_practice/01_DSA.md#next-greater-element-i)

**If time is left**

- **LeetCode 150:** [Evaluate Reverse Polish Notation](https://leetcode.com/problems/evaluate-reverse-polish-notation/) · medium · work out a formula where the operator comes after its two numbers · [answer 32](../interview_practice/01_DSA.md#evaluate-reverse-polish-notation)

## DSA session 9: Stacks that stay in order

**Length:** 45 min · **When:** after the DSA basics

**Topics:** Next larger value; nested text; things that cancel.

**1. Your book first**

- **[Book 5, Part 4](../../interviews/Book5_DSA/Book5_DSA_Part04.md), questions 3, 4, 13**
  - Q3: Daily temperatures
  - Q4: Decode string
  - Q13: Asteroid collision

**2. Then on the sites**

1. **LeetCode 739:** [Daily Temperatures](https://leetcode.com/problems/daily-temperatures/) · medium · for each day, say how many days until a warmer one · [answer 31](../interview_practice/01_DSA.md#daily-temperatures)
2. **LeetCode 394:** [Decode String](https://leetcode.com/problems/decode-string/) · medium · nested brackets

**If time is left**

- **LeetCode 735:** [Asteroid Collision](https://leetcode.com/problems/asteroid-collision/) · medium · values that cancel

## DSA session 10: Binary search 1

**Length:** 45 min · **When:** after the DSA basics

**Topics:** The loop without off-by-one mistakes; first and last place of a value; square root.

**1. Your book first**

- **[Book 5, Part 5](../../interviews/Book5_DSA/Book5_DSA_Part05.md), questions 8, 15, 16**
  - Q8: Lower and upper bound semantics and the bisect module
  - Q15: Integer square root
  - Q16: First bad version

**2. Then on the sites**

1. **LeetCode 69:** [Sqrt(x)](https://leetcode.com/problems/sqrtx/) · easy · compute the whole-number square root without a library · Reported: [Uber, data scientist](https://prachub.com/companies/uber/positions/data-scientist/categories/coding-and-algorithms) · [answer 35](../interview_practice/01_DSA.md#sqrtx)

**If time is left**

- **LeetCode 34:** [Find First and Last Position of Element in Sorted Array](https://leetcode.com/problems/find-first-and-last-position-of-element-in-sorted-array/) · medium · find where a value starts and ends in a sorted list · Reported: [Microsoft, data scientist](https://prachub.com/companies/microsoft/positions/data-scientist/categories/coding-and-algorithms) (asked as writing lower_bound) · [answer 40](../interview_practice/01_DSA.md#find-first-and-last-position-of-element-in-sorted-array)

## DSA session 11: Binary search 2

**Length:** 60 min · **When:** after the DSA basics

**Topics:** Rotated lists; searching for an answer, not a position.

**1. Your book first**

- **[Book 5, Part 5](../../interviews/Book5_DSA/Book5_DSA_Part05.md), questions 6, 2, 3, 5**
  - Q6: Find the minimum in a rotated sorted array
  - Q2: Search in a rotated sorted array
  - Q3: Koko eating bananas
  - Q5: Capacity to ship packages within D days

**2. Then on the sites**

1. **LeetCode 153:** [Find Minimum in Rotated Sorted Array](https://leetcode.com/problems/find-minimum-in-rotated-sorted-array/) · medium · A sorted list was cut and its two parts swapped. Find the smallest value · Reported: [Microsoft, data scientist](https://www.aced.io/guides/microsoft-data-scientist-interview) · [answer 36](../interview_practice/01_DSA.md#find-minimum-in-rotated-sorted-array)
2. **LeetCode 33:** [Search in Rotated Sorted Array](https://leetcode.com/problems/search-in-rotated-sorted-array/) · medium · find a value in a sorted list that was cut and swapped · Reported: [Microsoft, data scientist](https://prachub.com/companies/microsoft/positions/data-scientist/categories/coding-and-algorithms) (asked with duplicate values) · [answer 37](../interview_practice/01_DSA.md#search-in-rotated-sorted-array)
3. **LeetCode 875:** [Koko Eating Bananas](https://leetcode.com/problems/koko-eating-bananas/) · medium · find the slowest eating speed that still finishes all piles in time · [answer 38](../interview_practice/01_DSA.md#koko-eating-bananas)

**If time is left**

- **LeetCode 1011:** [Capacity To Ship Packages Within D Days](https://leetcode.com/problems/capacity-to-ship-packages-within-d-days/) · medium · searching for the smallest capacity

## DSA session 12: Linked lists 1

**Length:** 45 min · **When:** after the DSA basics

**Topics:** Reversing; merging; slow and fast pointers.

**1. Your book first**

- **[Book 5, Part 6](../../interviews/Book5_DSA/Book5_DSA_Part06.md), questions 1, 3, 2, 5**
  - Q1: Reverse a linked list
  - Q3: Merge two sorted linked lists
  - Q2: Detect a cycle in a linked list
  - Q5: Middle of a linked list

**2. Then on the sites**

1. **LeetCode 206:** [Reverse Linked List](https://leetcode.com/problems/reverse-linked-list/) · easy · turn a linked list around · [answer 41](../interview_practice/01_DSA.md#reverse-linked-list)
2. **LeetCode 21:** [Merge Two Sorted Lists](https://leetcode.com/problems/merge-two-sorted-lists/) · easy · join two sorted linked lists into one sorted list · [answer 42](../interview_practice/01_DSA.md#merge-two-sorted-lists)
3. **LeetCode 141:** [Linked List Cycle](https://leetcode.com/problems/linked-list-cycle/) · easy · check whether a linked list loops back on itself · [answer 43](../interview_practice/01_DSA.md#linked-list-cycle)

**If time is left**

- **LeetCode 234:** [Palindrome Linked List](https://leetcode.com/problems/palindrome-linked-list/) · easy · find the middle, then reverse

## DSA session 13: Linked lists 2

**Length:** 45 min · **When:** after the DSA basics

**Topics:** Dummy node; nth from the end; a cache from a map and a list.

**1. Your book first**

- **[Book 5, Part 6](../../interviews/Book5_DSA/Book5_DSA_Part06.md), questions 17, 6, 12, 11**
  - Q17: The dummy (sentinel) node technique
  - Q6: Remove the n-th node from the end
  - Q12: LRU cache: the linked-list idea
  - Q11: Add two numbers stored in reverse order

**2. Then on the sites**

1. **LeetCode 19:** [Remove Nth Node From End of List](https://leetcode.com/problems/remove-nth-node-from-end-of-list/) · medium · delete the nth node counted from the end, in one pass · [answer 45](../interview_practice/01_DSA.md#remove-nth-node-from-end-of-list)
2. **LeetCode 146:** [LRU Cache](https://leetcode.com/problems/lru-cache/) · medium · build a cache that forgets the item used longest ago when it is full · [answer 46](../interview_practice/01_DSA.md#lru-cache)

**If time is left**

- **LeetCode 2:** [Add Two Numbers](https://leetcode.com/problems/add-two-numbers/) · medium · carrying a digit

## DSA session 14: Trees 1: depth first

**Length:** 45 min · **When:** after the DSA basics

**Topics:** Recursion; depth; mirror; longest path.

**1. Your book first**

- **[Book 5, Part 7](../../interviews/Book5_DSA/Book5_DSA_Part07.md), questions 2, 6, 14, 5**
  - Q2: Maximum depth of a binary tree
  - Q6: Invert a binary tree
  - Q14: Symmetric tree
  - Q5: Diameter of a binary tree

**2. Then on the sites**

1. **LeetCode 104:** [Maximum Depth of Binary Tree](https://leetcode.com/problems/maximum-depth-of-binary-tree/) · easy · count the levels of a tree · [answer 47](../interview_practice/01_DSA.md#maximum-depth-of-binary-tree)
2. **LeetCode 226:** [Invert Binary Tree](https://leetcode.com/problems/invert-binary-tree/) · easy · mirror a tree, so left and right swap everywhere · Reported: [Google, data scientist](https://igotanoffer.com/blogs/tech/google-data-science-interview) · [answer 48](../interview_practice/01_DSA.md#invert-binary-tree)
3. **LeetCode 543:** [Diameter of Binary Tree](https://leetcode.com/problems/diameter-of-binary-tree/) · easy · find the longest path between any two nodes, counted in edges · Reported: [Meta, data scientist](https://prachub.com/companies/meta/positions/data-scientist/categories/coding-and-algorithms) · [answer 49](../interview_practice/01_DSA.md#diameter-of-binary-tree)

**If time is left**

- **LeetCode 101:** [Symmetric Tree](https://leetcode.com/problems/symmetric-tree/) · easy · check whether a tree is a mirror image of itself · [answer 51](../interview_practice/01_DSA.md#symmetric-tree)

## DSA session 15: Trees 2: level by level, and search trees

**Length:** 45 min · **When:** after the DSA basics

**Topics:** Queue by level; valid search tree; side view.

**1. Your book first**

- **[Book 5, Part 7](../../interviews/Book5_DSA/Book5_DSA_Part07.md), questions 1, 3, 8**
  - Q1: Level-order traversal
  - Q3: Validate a binary search tree
  - Q8: Right side view

**2. Then on the sites**

1. **LeetCode 102:** [Binary Tree Level Order Traversal](https://leetcode.com/problems/binary-tree-level-order-traversal/) · medium · list the tree values level by level · Reported: [Microsoft, data scientist](https://prachub.com/companies/microsoft/positions/data-scientist/categories/coding-and-algorithms) (asked as printing an org chart by level) · [answer 52](../interview_practice/01_DSA.md#binary-tree-level-order-traversal)
2. **LeetCode 98:** [Validate Binary Search Tree](https://leetcode.com/problems/validate-binary-search-tree/) · medium · check that every left value is smaller and every right value is larger, for the whole tree · [answer 53](../interview_practice/01_DSA.md#validate-binary-search-tree)

**If time is left**

- **LeetCode 199:** [Binary Tree Right Side View](https://leetcode.com/problems/binary-tree-right-side-view/) · medium · last node of each level

## DSA session 16: Trees 3: common ancestor

**Length:** 45 min · **When:** after the DSA basics

**Topics:** Answers passed up; in-order; paths that start anywhere.

**1. Your book first**

- **[Book 5, Part 7](../../interviews/Book5_DSA/Book5_DSA_Part07.md), questions 4, 10, 21**
  - Q4: Lowest common ancestor of a binary tree
  - Q10: Kth smallest in a BST
  - Q21: Path sum III

**2. Then on the sites**

1. **LeetCode 236:** [Lowest Common Ancestor of a Binary Tree](https://leetcode.com/problems/lowest-common-ancestor-of-a-binary-tree/) · medium · find the deepest node that has both given nodes below it · Reported: [Amazon, intern](https://leetcode.com/discuss/post/8596937/amazon-interview-experience-31-october-2-klm4/) · [answer 54](../interview_practice/01_DSA.md#lowest-common-ancestor-of-a-binary-tree)
2. **LeetCode 230:** [Kth Smallest Element in a BST](https://leetcode.com/problems/kth-smallest-element-in-a-bst/) · medium · find the kth smallest value in a binary search tree · [answer 55](../interview_practice/01_DSA.md#kth-smallest-element-in-a-bst)

**If time is left**

- **LeetCode 437:** [Path Sum III](https://leetcode.com/problems/path-sum-iii/) · medium · prefix sums on a tree

## DSA session 17: Heaps and top k

**Length:** 60 min · **When:** after the DSA basics

**Topics:** heapq; k largest; streams; closest points.

**1. Your book first**

- **[Book 5, Part 8](../../interviews/Book5_DSA/Book5_DSA_Part08.md), questions 2, 1, 7, 6**
  - Q2: Python heapq basics and the max-heap trick
  - Q1: Kth largest element in an array
  - Q7: Kth largest element in a stream
  - Q6: K closest points to the origin

**2. Then on the sites**

1. **LeetCode 703:** [Kth Largest Element in a Stream](https://leetcode.com/problems/kth-largest-element-in-a-stream/) · easy · numbers keep arriving. Always know the kth largest so far · [answer 57](../interview_practice/01_DSA.md#kth-largest-element-in-a-stream)
2. **LeetCode 215:** [Kth Largest Element in an Array](https://leetcode.com/problems/kth-largest-element-in-an-array/) · medium · find the kth largest number without sorting everything · Reported: [Amazon, data scientist intern, 2022](https://leetcode.com/discuss/interview-experience/1728249/); [Meta, data scientist](https://prachub.com/companies/meta/positions/data-scientist/categories/coding-and-algorithms) (asked with Quickselect) · [answer 58](../interview_practice/01_DSA.md#kth-largest-element-in-an-array)
3. **LeetCode 973:** [K Closest Points to Origin](https://leetcode.com/problems/k-closest-points-to-origin/) · medium · return the k points nearest to (0, 0) · [answer 59](../interview_practice/01_DSA.md#k-closest-points-to-origin)

**If time is left**

- **LeetCode 692:** [Top K Frequent Words](https://leetcode.com/problems/top-k-frequent-words/) · medium · heap with a tie rule

## DSA session 18: Intervals

**Length:** 45 min · **When:** after the DSA basics

**Topics:** Sort by start; merge; how many at once; fewest removals.

**1. Your book first**

- **[Book 5, Part 8](../../interviews/Book5_DSA/Book5_DSA_Part08.md), questions 4, 5, 15, 10**
  - Q4: Merge intervals
  - Q5: Meeting rooms II
  - Q15: Non-overlapping intervals
  - Q10: Insert interval

**2. Then on the sites**

1. **LeetCode 56:** [Merge Intervals](https://leetcode.com/problems/merge-intervals/) · medium · join time ranges that overlap · Reported: [Microsoft, senior applied scientist, posted April 2026](https://leetcode.com/discuss/post/7791470/microsoft-senior-applied-scientist-l63-i-jvy4/); [Amazon, data scientist](https://prachub.com/companies/amazon/positions/data-scientist/categories/coding-and-algorithms); [Uber, data scientist](https://prachub.com/companies/uber/positions/data-scientist/categories/coding-and-algorithms) (asked with a gap of up to 15) · [answer 61](../interview_practice/01_DSA.md#merge-intervals)
2. **LeetCode 1094:** [Car Pooling](https://leetcode.com/problems/car-pooling/) · medium · check whether one car has enough seats for all trips · Reported: [Uber, data scientist](https://prachub.com/companies/uber/positions/data-scientist/categories/coding-and-algorithms) (asked as 'can one car serve all riders' and as most trips at once) · [answer 62](../interview_practice/01_DSA.md#car-pooling)

**If time is left**

- **LeetCode 435:** [Non-overlapping Intervals](https://leetcode.com/problems/non-overlapping-intervals/) · medium · remove as few ranges as possible so none overlap · [answer 65](../interview_practice/01_DSA.md#non-overlapping-intervals)
- **LeetCode 57:** [Insert Interval](https://leetcode.com/problems/insert-interval/) · medium · add one range to a sorted list of ranges and merge where needed · [answer 64](../interview_practice/01_DSA.md#insert-interval)

## DSA session 19: Greedy choices

**Length:** 45 min · **When:** after the DSA basics

**Topics:** Reach; fuel; why the best next step can be wrong.

**1. Your book first**

- **[Book 5, Part 8](../../interviews/Book5_DSA/Book5_DSA_Part08.md), questions 12, 13, 33, 9**
  - Q12: Jump game (can you reach the end)
  - Q13: Gas station on a circle
  - Q33: When greedy fails
  - Q9: Task scheduler with cooldown

**2. Then on the sites**

1. **LeetCode 55:** [Jump Game](https://leetcode.com/problems/jump-game/) · medium · each number is your longest jump from there. Can you reach the end? · [answer 63](../interview_practice/01_DSA.md#jump-game)
2. **LeetCode 134:** [Gas Station](https://leetcode.com/problems/gas-station/) · medium · one pass around a circle

**If time is left**

- **LeetCode 621:** [Task Scheduler](https://leetcode.com/problems/task-scheduler/) · medium · most frequent first

## DSA session 20: Graphs 1: grids

**Length:** 45 min · **When:** after the DSA basics

**Topics:** Breadth and depth first; marking visited; spreading from many starts.

**1. Your book first**

- **[Book 5, Part 9](../../interviews/Book5_DSA/Book5_DSA_Part09.md), questions 3, 13, 1, 4**
  - Q3: BFS and DFS orders, iterative
  - Q13: Flood fill. image is an m x n grid of integers
  - Q1: Number of islands
  - Q4: Rotting oranges

**2. Then on the sites**

1. **LeetCode 733:** [Flood Fill](https://leetcode.com/problems/flood-fill/) · easy · recolour a connected area of a picture, like the paint bucket tool · [answer 66](../interview_practice/01_DSA.md#flood-fill)
2. **LeetCode 200:** [Number of Islands](https://leetcode.com/problems/number-of-islands/) · medium · count the separate groups of land cells in a map · [answer 68](../interview_practice/01_DSA.md#number-of-islands)

**If time is left**

- **LeetCode 994:** [Rotting Oranges](https://leetcode.com/problems/rotting-oranges/) · medium · rot spreads to neighbours every minute. How long until all oranges are rotten? · [answer 72](../interview_practice/01_DSA.md#rotting-oranges)

## DSA session 21: Graphs 2: connections, order and shortest path

**Length:** 60 min · **When:** after the DSA basics

**Topics:** Groups; courses with prerequisites; fewest steps.

**1. Your book first**

- **[Book 5, Part 9](../../interviews/Book5_DSA/Book5_DSA_Part09.md), questions 21, 2, 23**
  - Q21: Number of provinces from an adjacency matrix
  - Q2: Course schedule
  - Q23: Shortest path in a binary matrix with 8-directional moves

**2. Then on the sites**

1. **LeetCode 547:** [Number of Provinces](https://leetcode.com/problems/number-of-provinces/) · medium · count the groups of cities that are linked to each other · Reported: [Amazon, applied scientist](https://igotanoffer.com/en/advice/amazon-applied-scientist-interview) (asked as connected components) · [answer 69](../interview_practice/01_DSA.md#number-of-provinces)
2. **LeetCode 207:** [Course Schedule](https://leetcode.com/problems/course-schedule/) · medium · courses depend on other courses. Can all of them be finished? · Reported: [Meesho, data scientist 1, Bengaluru, April 2025](https://leetcode.com/discuss/interview-experience/6746173/) (asked as the most libraries you can install) · [answer 71](../interview_practice/01_DSA.md#course-schedule)
3. **LeetCode 1091:** [Shortest Path in Binary Matrix](https://leetcode.com/problems/shortest-path-in-binary-matrix/) · medium · find the shortest way from the top-left to the bottom-right through empty cells, moving in 8 directions · Reported: [Amazon, data scientist](https://prachub.com/companies/amazon/positions/data-scientist/categories/coding-and-algorithms); [Amazon, applied scientist](https://igotanoffer.com/en/advice/amazon-applied-scientist-interview) (asked as a path through a maze) · [answer 70](../interview_practice/01_DSA.md#shortest-path-in-binary-matrix)

**If time is left**

- **LeetCode 399:** [Evaluate Division](https://leetcode.com/problems/evaluate-division/) · medium · ratios as a graph · Reported: [Amazon, intern](https://leetcode.com/discuss/post/8596937/amazon-interview-experience-31-october-2-klm4/)

## DSA session 22: Dynamic programming 1: one line

**Length:** 60 min · **When:** after the DSA basics

**Topics:** Recursion, then memory, then a loop; take it or skip it; best run.

**1. Your book first**

- **[Book 5, Part 10](../../interviews/Book5_DSA/Book5_DSA_Part10.md), questions 23, 4, 2, 3**
  - Q23: Fibonacci three ways
  - Q4: Climbing stairs
  - Q2: House robber
  - Q3: Maximum subarray

**2. Then on the sites**

1. **LeetCode 509:** [Fibonacci Number](https://leetcode.com/problems/fibonacci-number/) · easy · compute the nth Fibonacci number efficiently · Reported: [Google, data scientist](https://prachub.com/companies/google/positions/data-scientist/categories/coding-and-algorithms) · [answer 73](../interview_practice/01_DSA.md#fibonacci-number)
2. **LeetCode 70:** [Climbing Stairs](https://leetcode.com/problems/climbing-stairs/) · easy · count the ways to climb n steps, taking 1 or 2 at a time · Reported: [Amazon's own sample question for applied scientists](https://atoz.amazon/en-us/jobs/hiring-process/interview-prep/applied-scientist); [Tiger Analytics, analyst and data science track](https://interviewquestions.app/tiger-analytics/interview-experience/); [Squarepoint, with a given set of step sizes](https://prachub.com/positions/data-scientist/categories/coding-and-algorithms) · [answer 74](../interview_practice/01_DSA.md#climbing-stairs)
3. **LeetCode 53:** [Maximum Subarray](https://leetcode.com/problems/maximum-subarray/) · medium · find the continuous stretch with the largest sum · Reported: [Akuna Capital question on DataLemur](https://datalemur.com/questions); Mastercard Pune, in [Book 7 in this repo](../../interviews/Book7_Companies/) · [answer 76](../interview_practice/01_DSA.md#maximum-subarray)
4. **LeetCode 198:** [House Robber](https://leetcode.com/problems/house-robber/) · medium · pick numbers with the largest total, never two next to each other · Reported: [Amazon, applied scientist](https://igotanoffer.com/en/advice/amazon-applied-scientist-interview) · [answer 77](../interview_practice/01_DSA.md#house-robber)

**If time is left**

- **LeetCode 152:** [Maximum Product Subarray](https://leetcode.com/problems/maximum-product-subarray/) · medium · keep the smallest too

## DSA session 23: Dynamic programming 2: coins and sequences

**Length:** 45 min · **When:** after the DSA basics

**Topics:** Fewest coins; longest rising run; can it be split.

**1. Your book first**

- **[Book 5, Part 10](../../interviews/Book5_DSA/Book5_DSA_Part10.md), questions 1, 5, 7**
  - Q1: Coin change, minimum number of coins
  - Q5: Longest increasing subsequence, O
  - Q7: Partition equal subset sum

**2. Then on the sites**

1. **LeetCode 322:** [Coin Change](https://leetcode.com/problems/coin-change/) · medium · make an amount with as few coins as possible · Reported: [Amazon question on DataLemur](https://datalemur.com/questions) · [answer 78](../interview_practice/01_DSA.md#coin-change)
2. **LeetCode 300:** [Longest Increasing Subsequence](https://leetcode.com/problems/longest-increasing-subsequence/) · medium · find the longest rising sequence, where you may skip numbers · [answer 80](../interview_practice/01_DSA.md#longest-increasing-subsequence)

**If time is left**

- **LeetCode 416:** [Partition Equal Subset Sum](https://leetcode.com/problems/partition-equal-subset-sum/) · medium · can two halves match

## DSA session 24: Dynamic programming 3: grids and two texts

**Length:** 60 min · **When:** after the DSA basics

**Topics:** Paths; cheapest path; longest common part; edits.

**1. Your book first**

- **[Book 5, Part 11](../../interviews/Book5_DSA/Book5_DSA_Part11.md), questions 3, 4, 1, 2**
  - Q3: Unique paths in a grid
  - Q4: Minimum path sum
  - Q1: Longest common subsequence
  - Q2: Edit distance

**2. Then on the sites**

1. **LeetCode 62:** [Unique Paths](https://leetcode.com/problems/unique-paths/) · medium · count the ways through a grid, moving only right or down · [answer 79](../interview_practice/01_DSA.md#unique-paths)
2. **LeetCode 64:** [Minimum Path Sum](https://leetcode.com/problems/minimum-path-sum/) · medium · cheapest path · Reported: [Walmart, senior data scientist](https://medium.com/interview-preparation/walmart-interview-for-senior-data-scientist-role-13cb05f94146)
3. **LeetCode 1143:** [Longest Common Subsequence](https://leetcode.com/problems/longest-common-subsequence/) · medium · find the length of the longest sequence of letters that two words share in order · [answer 81](../interview_practice/01_DSA.md#longest-common-subsequence)

**If time is left**

- **LeetCode 72:** [Edit Distance](https://leetcode.com/problems/edit-distance/) · medium · count the fewest letter changes that turn one word into another · [answer 83](../interview_practice/01_DSA.md#edit-distance)

## DSA session 25: Backtracking

**Length:** 45 min · **When:** after the DSA basics

**Topics:** Choose, go on, undo; subsets; orders; valid brackets.

**1. Your book first**

- **[Book 5, Part 12](../../interviews/Book5_DSA/Book5_DSA_Part12.md), questions 2, 3, 5, 7**
  - Q2: Subsets (power set) of distinct integers
  - Q3: Permutations of distinct integers
  - Q5: Generate parentheses
  - Q7: Combination sum with unlimited reuse

**2. Then on the sites**

1. **LeetCode 78:** [Subsets](https://leetcode.com/problems/subsets/) · medium · list every possible subset of a set · [answer 85](../interview_practice/01_DSA.md#subsets)
2. **LeetCode 46:** [Permutations](https://leetcode.com/problems/permutations/) · medium · list every possible order of the numbers · [answer 86](../interview_practice/01_DSA.md#permutations)

**If time is left**

- **LeetCode 22:** [Generate Parentheses](https://leetcode.com/problems/generate-parentheses/) · medium · only valid choices
- **LeetCode 39:** [Combination Sum](https://leetcode.com/problems/combination-sum/) · medium · find all groups of numbers that add up to a target. Numbers can repeat · [answer 87](../interview_practice/01_DSA.md#combination-sum)

## DSA session 26: Matrices

**Length:** 45 min · **When:** after the DSA basics

**Topics:** Turn in place; spiral; marking rows and columns.

**1. Your book first**

- **[Book 5, Part 13](../../interviews/Book5_DSA/Book5_DSA_Part13.md), questions 2, 3, 8**
  - Q2: Rotate an n x n matrix by 90 degrees clockwise in place
  - Q3: Spiral order of a matrix
  - Q8: Set matrix zeroes in O

**2. Then on the sites**

1. **LeetCode 48:** [Rotate Image](https://leetcode.com/problems/rotate-image/) · medium · turn a square grid 90 degrees clockwise, in place · Reported: [Microsoft, data scientist](https://prachub.com/companies/microsoft/positions/data-scientist/categories/coding-and-algorithms); [Adobe and Salesforce versions on DataLemur](https://datalemur.com/questions) · [answer 90](../interview_practice/01_DSA.md#rotate-image)
2. **LeetCode 54:** [Spiral Matrix](https://leetcode.com/problems/spiral-matrix/) · medium · read a grid in a spiral from the outside in · Reported: [Walmart question on DataLemur](https://datalemur.com/questions) · [answer 95](../interview_practice/01_DSA.md#spiral-matrix)

**If time is left**

- **LeetCode 73:** [Set Matrix Zeroes](https://leetcode.com/problems/set-matrix-zeroes/) · medium · if a cell is 0, set its whole row and column to 0 · [answer 96](../interview_practice/01_DSA.md#set-matrix-zeroes)

## DSA session 27: Random picks and number theory

**Length:** 60 min · **When:** after the DSA basics

**Topics:** Picks by weight; a random node; a point in a circle; primes.

**1. Your book first**

- **[Book 5, Part 13](../../interviews/Book5_DSA/Book5_DSA_Part13.md), questions 4, 6, 20**
  - Q4: Random pick with weights, using prefix sums and bisect
  - Q6: Reservoir sampling with a reservoir of size one, checked exactly
  - Q20: Count primes below n with the sieve of Eratosthenes

**2. Then on the sites**

1. **LeetCode 528:** [Random Pick with Weight](https://leetcode.com/problems/random-pick-with-weight/) · medium · pick a position at random, where bigger weights are picked more often · Reported: [LinkedIn, data scientist](https://prachub.com/companies/linkedin/positions/data-scientist/categories/coding-and-algorithms); [Uber, data scientist](https://prachub.com/companies/uber/positions/data-scientist/categories/coding-and-algorithms) (asked without replacement) · [answer 91](../interview_practice/01_DSA.md#random-pick-with-weight)
2. **LeetCode 382:** [Linked List Random Node](https://leetcode.com/problems/linked-list-random-node/) · medium · return a random node when you do not know the length · Reported: [LinkedIn, data scientist](https://prachub.com/companies/linkedin/positions/data-scientist/categories/coding-and-algorithms) (asked as sampling from an endless stream); [Amazon, data scientist](https://prachub.com/companies/amazon/positions/data-scientist/categories/coding-and-algorithms) (asked as reservoir sampling) · [answer 92](../interview_practice/01_DSA.md#linked-list-random-node)
3. **LeetCode 478:** [Generate Random Point in a Circle](https://leetcode.com/problems/generate-random-point-in-a-circle/) · medium · draw points evenly spread over a circle · Reported: [Waymo, data scientist, listed September 2026](https://prachub.com/interview-questions/sample-points-uniformly-from-a-unit-disk); [Meesho, data scientist 1, Bengaluru, April 2025](https://leetcode.com/discuss/interview-experience/6746173/) · [answer 93](../interview_practice/01_DSA.md#generate-random-point-in-a-circle)

**If time is left**

- **LeetCode 204:** [Count Primes](https://leetcode.com/problems/count-primes/) · medium · count the primes below n · Reported: [Amazon, data scientist](https://prachub.com/companies/amazon/positions/data-scientist/categories/coding-and-algorithms) · [answer 94](../interview_practice/01_DSA.md#count-primes)

## DSA session 28: Design a small class

**Length:** 45 min · **When:** after the DSA basics

**Topics:** Prefix tree; O(1) random; values by time.

**1. Your book first**

- **[Book 5, Part 12](../../interviews/Book5_DSA/Book5_DSA_Part12.md), question 1**
  - Q1: Implement a trie
- **[Book 5, Part 1](../../interviews/Book5_DSA/Book5_DSA_Part01.md), question 17**
  - Q17: Randomised set with O

**2. Then on the sites**

1. **LeetCode 208:** [Implement Trie (Prefix Tree)](https://leetcode.com/problems/implement-trie-prefix-tree/) · medium · tree of letters
2. **LeetCode 380:** [Insert Delete GetRandom O(1)](https://leetcode.com/problems/insert-delete-getrandom-o1/) · medium · list and map together

**If time is left**

- **LeetCode 981:** [Time Based Key-Value Store](https://leetcode.com/problems/time-based-key-value-store/) · medium · binary search by time

## DSA session 29: Practical round: fix, extend and check code

**Length:** 75 min · **When:** after the DSA basics

**Topics:** Finding bugs with tests; checking an AI's answer; a log-processing task in parts.

**1. Your book first**

- **[Book 5, Part 12](../../interviews/Book5_DSA/Book5_DSA_Part12.md), questions 9, 10, 11**
  - Q9: Debugging round
  - Q10: AI-assisted round
  - Q11: Multi-part practical round

**If time is left**

- **HackerRank:** [Word Order](https://www.hackerrank.com/challenges/word-order/problem) · medium · warm-up: counting in order
