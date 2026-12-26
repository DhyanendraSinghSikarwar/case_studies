# DSA questions

96 questions: 37 easy, 59 medium. 61 are marked **Must do**, so start with those.

Easy and medium questions only, in Python. Hard ones are left out on purpose.

**How to use this file**

1. Take the topics in order. Each starts easy and moves to medium.
2. Open the link and try for 25 minutes, talking aloud.
3. Stuck? Open the hint first, then the answer. Close it and write the code again from a blank page.
4. Tick it in the [tracker](tracker.html). Mark it "redo" if you needed the answer.

Every answer was run on test cases before it went in. On LeetCode, pick Python3 and paste the whole class. `ListNode` and `TreeNode` are supplied by the site.

**Reported** means a candidate report or a question site says the company asked it, with the source linked. 49 questions have that. The other 47 are ones I added to cover the topic, or that a question site lists without a company. Reports are not confirmed by the companies.

## Topics

| Topic | Questions | Must do | Levels |
| --- | --- | --- | --- |
| [Arrays and hashing](#arrays-and-hashing) | 14 | 9 | 9 easy, 5 medium |
| [Two pointers](#two-pointers) | 7 | 5 | 4 easy, 3 medium |
| [Sliding window](#sliding-window) | 6 | 4 | 2 easy, 4 medium |
| [Stack and queue](#stack-and-queue) | 5 | 4 | 2 easy, 3 medium |
| [Binary search](#binary-search) | 8 | 6 | 3 easy, 5 medium |
| [Linked lists](#linked-lists) | 6 | 5 | 4 easy, 2 medium |
| [Trees](#trees) | 10 | 6 | 5 easy, 5 medium |
| [Heaps and top k](#heaps-and-top-k) | 3 | 3 | 1 easy, 2 medium |
| [Intervals and greedy](#intervals-and-greedy) | 6 | 3 | 1 easy, 5 medium |
| [Graphs and grids](#graphs-and-grids) | 7 | 5 | 2 easy, 5 medium |
| [Dynamic programming](#dynamic-programming) | 12 | 6 | 3 easy, 9 medium |
| [Backtracking](#backtracking) | 4 | 1 | 4 medium |
| [Matrix, maths and random sampling](#matrix-maths-and-random-sampling) | 8 | 4 | 1 easy, 7 medium |

## Arrays and hashing

Remember what you have already seen in a dictionary or set, so you never search the list twice.

Learn it first in [Book 5, Part 1](../../interviews/Book5_DSA/Book5_DSA_Part01.md).

<a id="two-sum"></a>

### 1. [Two Sum](https://leetcode.com/problems/two-sum/)

Easy · **Must do** · All companies

Find the positions of two numbers that add up to a target.

Reported: [Amazon, data scientist](https://prachub.com/companies/amazon/positions/data-scientist/categories/coding-and-algorithms); [Zepto, data scientist 2, Bengaluru, posted January 2025](https://medium.com/@sajit9285/my-data-scientist-2-interview-experience-at-zepto-efe79364b732) (asked as pairs whose sum is a power of 3).

<details><summary>Hint</summary>

For each number, check whether the number you still need was seen earlier. A dictionary stores value -> position.

</details>

<details><summary>Answer</summary>

```python
class Solution:
    def twoSum(self, nums, target):
        seen = {}                      # value -> index
        for i, x in enumerate(nums):
            if target - x in seen:
                return [seen[target - x], i]
            seen[x] = i
```

O(n) time, O(n) space.

</details>

<a id="contains-duplicate"></a>

### 2. [Contains Duplicate](https://leetcode.com/problems/contains-duplicate/)

Easy · **Must do** · All companies

Say whether any number appears more than once.

<details><summary>Hint</summary>

A set drops repeats, so compare its size with the list.

</details>

<details><summary>Answer</summary>

```python
class Solution:
    def containsDuplicate(self, nums):
        return len(set(nums)) != len(nums)
```

O(n) time, O(n) space.

</details>

<a id="valid-anagram"></a>

### 3. [Valid Anagram](https://leetcode.com/problems/valid-anagram/)

Easy · **Must do** · All companies

Check whether two words use exactly the same letters.

Reported: [Google, data scientist](https://prachub.com/companies/google/positions/data-scientist/categories/coding-and-algorithms); [Uber, data scientist](https://prachub.com/companies/uber/positions/data-scientist/categories/coding-and-algorithms).

<details><summary>Hint</summary>

Count the letters of both words and compare the counts.

</details>

<details><summary>Answer</summary>

```python
from collections import Counter

class Solution:
    def isAnagram(self, s, t):
        return Counter(s) == Counter(t)
```

O(n) time, O(1) space for a fixed alphabet.

</details>

<a id="fizz-buzz"></a>

### 4. [Fizz Buzz](https://leetcode.com/problems/fizz-buzz/)

Easy · **Must do** · All companies

Print 1 to n, replacing multiples of 3, 5 and both with words.

Reported: [Uber, data scientist](https://prachub.com/companies/uber/positions/data-scientist/categories/coding-and-algorithms).

<details><summary>Hint</summary>

Test the combined case (15) first, otherwise the 3 or 5 test catches it.

</details>

<details><summary>Answer</summary>

```python
class Solution:
    def fizzBuzz(self, n):
        out = []
        for i in range(1, n + 1):
            if i % 15 == 0:
                out.append("FizzBuzz")
            elif i % 3 == 0:
                out.append("Fizz")
            elif i % 5 == 0:
                out.append("Buzz")
            else:
                out.append(str(i))
        return out
```

O(n) time.

</details>

<a id="move-zeroes"></a>

### 5. [Move Zeroes](https://leetcode.com/problems/move-zeroes/)

Easy · **Must do** · All companies

Push all zeros to the end in place, keeping the other numbers in order.

Reported: [Uber, data scientist](https://prachub.com/companies/uber/positions/data-scientist/categories/coding-and-algorithms) (asked as moving zeros to the front).

<details><summary>Hint</summary>

Keep a write position. Every non-zero number is swapped into that position.

</details>

<details><summary>Answer</summary>

```python
class Solution:
    def moveZeroes(self, nums):
        write = 0
        for read in range(len(nums)):
            if nums[read] != 0:
                nums[write], nums[read] = nums[read], nums[write]
                write += 1
```

O(n) time, O(1) space.

</details>

<a id="majority-element"></a>

### 6. [Majority Element](https://leetcode.com/problems/majority-element/)

Easy · All companies

Find the value that fills more than half of the list.

<details><summary>Hint</summary>

Vote counting: a matching value adds a vote, a different one cancels a vote. The majority value always survives.

</details>

<details><summary>Answer</summary>

```python
class Solution:
    def majorityElement(self, nums):
        candidate, votes = None, 0
        for x in nums:
            if votes == 0:
                candidate = x
            votes += 1 if x == candidate else -1
        return candidate
```

O(n) time, O(1) space.

</details>

<a id="missing-number"></a>

### 7. [Missing Number](https://leetcode.com/problems/missing-number/)

Easy · All companies

One number from 0 to n is missing. Find it.

Seen: [listed without a company](https://prachub.com/positions/data-scientist/categories/coding-and-algorithms).

<details><summary>Hint</summary>

The full sum is n(n+1)/2. Subtract what you actually have.

</details>

<details><summary>Answer</summary>

```python
class Solution:
    def missingNumber(self, nums):
        n = len(nums)
        return n * (n + 1) // 2 - sum(nums)
```

O(n) time, O(1) space.

</details>

<a id="longest-continuous-increasing-subsequence"></a>

### 8. [Longest Continuous Increasing Subsequence](https://leetcode.com/problems/longest-continuous-increasing-subsequence/)

Easy · All companies

Find the length of the longest stretch where each number is larger than the one before.

Reported: [Google, data scientist](https://prachub.com/companies/google/positions/data-scientist/categories/coding-and-algorithms).

<details><summary>Hint</summary>

Extend the current run while numbers rise, otherwise restart at 1.

</details>

<details><summary>Answer</summary>

```python
class Solution:
    def findLengthOfLCIS(self, nums):
        best = run = 1 if nums else 0
        for i in range(1, len(nums)):
            run = run + 1 if nums[i] > nums[i - 1] else 1
            best = max(best, run)
        return best
```

O(n) time, O(1) space.

</details>

<a id="maximum-population-year"></a>

### 9. [Maximum Population Year](https://leetcode.com/problems/maximum-population-year/)

Easy · All companies

Given birth and death years, find the earliest year with the most people alive.

Reported: [Meesho, data scientist 1, Bengaluru, April 2025](https://leetcode.com/discuss/interview-experience/6746173/).

<details><summary>Hint</summary>

Add 1 at each birth year and subtract 1 at each death year, then walk the years with a running total.

</details>

<details><summary>Answer</summary>

```python
class Solution:
    def maximumPopulation(self, logs):
        change = [0] * 102             # years 1950 to 2051
        for birth, death in logs:
            change[birth - 1950] += 1
            change[death - 1950] -= 1
        best_year, best, alive = 1950, 0, 0
        for i, c in enumerate(change):
            alive += c
            if alive > best:
                best, best_year = alive, 1950 + i
        return best_year
```

O(n) time, O(1) space (101 years).

</details>

<a id="group-anagrams"></a>

### 10. [Group Anagrams](https://leetcode.com/problems/group-anagrams/)

Medium · **Must do** · All companies

Put words that are anagrams of each other into the same group.

<details><summary>Hint</summary>

Anagrams look the same once their letters are sorted, so use the sorted word as a dictionary key.

</details>

<details><summary>Answer</summary>

```python
from collections import defaultdict

class Solution:
    def groupAnagrams(self, strs):
        groups = defaultdict(list)
        for w in strs:
            groups["".join(sorted(w))].append(w)
        return list(groups.values())
```

O(n * k log k) time for words of length k.

</details>

<a id="top-k-frequent-elements"></a>

### 11. [Top K Frequent Elements](https://leetcode.com/problems/top-k-frequent-elements/)

Medium · **Must do** · All companies

Return the k values that appear most often.

Reported: [Amazon, data scientist](https://prachub.com/companies/amazon/positions/data-scientist/categories/coding-and-algorithms) (asked as ranking word frequencies).

<details><summary>Hint</summary>

Count first, then let a heap pick the k largest counts.

</details>

<details><summary>Answer</summary>

```python
import heapq
from collections import Counter

class Solution:
    def topKFrequent(self, nums, k):
        count = Counter(nums)
        return heapq.nlargest(k, count, key=count.get)
```

O(n log k) time, O(n) space.

</details>

<a id="product-of-array-except-self"></a>

### 12. [Product of Array Except Self](https://leetcode.com/problems/product-of-array-except-self/)

Medium · **Must do** · All companies

For each position, multiply all the other numbers, without using division.

Reported: [Microsoft, data scientist](https://prachub.com/companies/microsoft/positions/data-scientist/categories/coding-and-algorithms).

<details><summary>Hint</summary>

The answer is (product of everything on the left) times (product of everything on the right). Do one pass for each side.

</details>

<details><summary>Answer</summary>

```python
class Solution:
    def productExceptSelf(self, nums):
        n = len(nums)
        out = [1] * n
        left = 1
        for i in range(n):
            out[i] = left
            left *= nums[i]
        right = 1
        for i in range(n - 1, -1, -1):
            out[i] *= right
            right *= nums[i]
        return out
```

O(n) time, O(1) extra space.

</details>

<a id="subarray-sum-equals-k"></a>

### 13. [Subarray Sum Equals K](https://leetcode.com/problems/subarray-sum-equals-k/)

Medium · **Must do** · All companies

Count the continuous stretches whose sum is k.

Reported: [Google, data scientist](https://prachub.com/companies/google/positions/data-scientist/categories/coding-and-algorithms) (asked for the longest such stretch).

<details><summary>Hint</summary>

Keep running totals. If (total - k) was a running total before, the stretch in between adds up to k.

</details>

<details><summary>Answer</summary>

```python
from collections import defaultdict

class Solution:
    def subarraySum(self, nums, k):
        times_seen = defaultdict(int)
        times_seen[0] = 1              # the empty start
        total = count = 0
        for x in nums:
            total += x
            count += times_seen[total - k]
            times_seen[total] += 1
        return count
```

O(n) time, O(n) space.

</details>

<a id="longest-consecutive-sequence"></a>

### 14. [Longest Consecutive Sequence](https://leetcode.com/problems/longest-consecutive-sequence/)

Medium · All companies

Find the longest run of consecutive values (like 4, 5, 6) in an unsorted list, in linear time.

Reported: [FAANG question on DataLemur](https://datalemur.com/questions).

<details><summary>Hint</summary>

Put all values in a set. Start counting only from numbers that have no left neighbour.

</details>

<details><summary>Answer</summary>

```python
class Solution:
    def longestConsecutive(self, nums):
        values = set(nums)
        best = 0
        for x in values:
            if x - 1 not in values:    # x starts a run
                length = 1
                while x + length in values:
                    length += 1
                best = max(best, length)
        return best
```

O(n) time, O(n) space.

</details>

## Two pointers

On a sorted list, or when working from both ends, move two positions instead of using two loops.

Learn it first in [Book 5, Part 2](../../interviews/Book5_DSA/Book5_DSA_Part02.md).

<a id="valid-palindrome"></a>

### 15. [Valid Palindrome](https://leetcode.com/problems/valid-palindrome/)

Easy · **Must do** · All companies

Check whether a sentence reads the same backwards, ignoring punctuation and case.

<details><summary>Hint</summary>

Clean the text first, then compare it with its reverse. In the interview, also mention the two-pointer version, which needs no extra space.

</details>

<details><summary>Answer</summary>

```python
class Solution:
    def isPalindrome(self, s):
        clean = [c.lower() for c in s if c.isalnum()]
        return clean == clean[::-1]
```

O(n) time, O(n) space.

</details>

<a id="merge-sorted-array"></a>

### 16. [Merge Sorted Array](https://leetcode.com/problems/merge-sorted-array/)

Easy · **Must do** · All companies

Merge two sorted lists into the first one, which has free space at its end.

Reported: [Amazon, data scientist](https://prachub.com/companies/amazon/positions/data-scientist/categories/coding-and-algorithms) (asked as merging k sorted streams).

<details><summary>Hint</summary>

Fill from the back, always placing the larger of the two last values, so nothing is overwritten.

</details>

<details><summary>Answer</summary>

```python
class Solution:
    def merge(self, nums1, m, nums2, n):
        i, j, write = m - 1, n - 1, m + n - 1
        while j >= 0:
            if i >= 0 and nums1[i] > nums2[j]:
                nums1[write] = nums1[i]
                i -= 1
            else:
                nums1[write] = nums2[j]
                j -= 1
            write -= 1
```

O(m + n) time, O(1) space.

</details>

<a id="remove-duplicates-from-sorted-array"></a>

### 17. [Remove Duplicates from Sorted Array](https://leetcode.com/problems/remove-duplicates-from-sorted-array/)

Easy · All companies

Keep one copy of each value at the front of a sorted list and return how many there are.

Reported: [Google, data scientist](https://prachub.com/companies/google/positions/data-scientist/categories/coding-and-algorithms) (asked as removing duplicates while keeping order).

<details><summary>Hint</summary>

Write a value only when it differs from the last value written.

</details>

<details><summary>Answer</summary>

```python
class Solution:
    def removeDuplicates(self, nums):
        write = 0
        for x in nums:
            if write == 0 or x != nums[write - 1]:
                nums[write] = x
                write += 1
        return write
```

O(n) time, O(1) space.

</details>

<a id="squares-of-a-sorted-array"></a>

### 18. [Squares of a Sorted Array](https://leetcode.com/problems/squares-of-a-sorted-array/)

Easy · All companies

Return the squares of a sorted list (it can hold negatives) in sorted order.

<details><summary>Hint</summary>

The largest square is always at one of the two ends. Fill the answer from the back.

</details>

<details><summary>Answer</summary>

```python
class Solution:
    def sortedSquares(self, nums):
        out = [0] * len(nums)
        left, right = 0, len(nums) - 1
        for write in range(len(nums) - 1, -1, -1):
            if abs(nums[left]) > abs(nums[right]):
                out[write] = nums[left] ** 2
                left += 1
            else:
                out[write] = nums[right] ** 2
                right -= 1
        return out
```

O(n) time, O(n) space.

</details>

<a id="two-sum-ii-input-array-is-sorted"></a>

### 19. [Two Sum II - Input Array Is Sorted](https://leetcode.com/problems/two-sum-ii-input-array-is-sorted/)

Medium · **Must do** · All companies

Same as Two Sum, but the list is sorted and you may not use extra memory.

Reported: [Amazon, data scientist](https://prachub.com/companies/amazon/positions/data-scientist/categories/coding-and-algorithms) (two-sum variants).

<details><summary>Hint</summary>

Start at both ends. If the sum is too small move the left side up, if too big move the right side down.

</details>

<details><summary>Answer</summary>

```python
class Solution:
    def twoSum(self, numbers, target):
        left, right = 0, len(numbers) - 1
        while left < right:
            total = numbers[left] + numbers[right]
            if total == target:
                return [left + 1, right + 1]
            if total < target:
                left += 1
            else:
                right -= 1
```

O(n) time, O(1) space.

</details>

<a id="3sum"></a>

### 20. [3Sum](https://leetcode.com/problems/3sum/)

Medium · **Must do** · All companies

Find all different triples that add up to zero.

Reported: [Tiger Analytics, analyst and data science track](https://interviewquestions.app/tiger-analytics/interview-experience/).

<details><summary>Hint</summary>

Sort, fix one number, then run the two-pointer search on the rest. Skip repeated values so no triple appears twice.

</details>

<details><summary>Answer</summary>

```python
class Solution:
    def threeSum(self, nums):
        nums.sort()
        out = []
        for i, first in enumerate(nums):
            if first > 0:
                break
            if i > 0 and first == nums[i - 1]:
                continue
            left, right = i + 1, len(nums) - 1
            while left < right:
                total = first + nums[left] + nums[right]
                if total < 0:
                    left += 1
                elif total > 0:
                    right -= 1
                else:
                    out.append([first, nums[left], nums[right]])
                    left += 1
                    while left < right and nums[left] == nums[left - 1]:
                        left += 1
        return out
```

O(n^2) time.

</details>

<a id="container-with-most-water"></a>

### 21. [Container With Most Water](https://leetcode.com/problems/container-with-most-water/)

Medium · **Must do** · All companies

Pick two vertical lines that hold the most water between them.

<details><summary>Hint</summary>

Start with the widest pair. The shorter line limits the water, so only moving that one can help.

</details>

<details><summary>Answer</summary>

```python
class Solution:
    def maxArea(self, height):
        left, right, best = 0, len(height) - 1, 0
        while left < right:
            best = max(best, (right - left) * min(height[left], height[right]))
            if height[left] < height[right]:
                left += 1
            else:
                right -= 1
        return best
```

O(n) time, O(1) space.

</details>

## Sliding window

For questions about a continuous stretch, grow a window on the right and shrink it on the left.

Learn it first in [Book 5, Part 2](../../interviews/Book5_DSA/Book5_DSA_Part02.md).

<a id="best-time-to-buy-and-sell-stock"></a>

### 22. [Best Time to Buy and Sell Stock](https://leetcode.com/problems/best-time-to-buy-and-sell-stock/)

Easy · **Must do** · All companies

Buy on one day and sell on a later day for the best profit.

Reported: [Swiggy, data scientist 1, 2025](https://leetcode.com/discuss/post/6740564/swiggy-data-scientist-1-interview-by-kus-uba1/); [Tiger Analytics, analyst and data science track](https://interviewquestions.app/tiger-analytics/interview-experience/); [Amazon, data scientist](https://prachub.com/companies/amazon/positions/data-scientist/categories/coding-and-algorithms).

<details><summary>Hint</summary>

Walk through the days, remember the lowest price so far, and check today's profit against it.

</details>

<details><summary>Answer</summary>

```python
class Solution:
    def maxProfit(self, prices):
        lowest, best = float("inf"), 0
        for p in prices:
            lowest = min(lowest, p)
            best = max(best, p - lowest)
        return best
```

O(n) time, O(1) space.

</details>

<a id="maximum-average-subarray-i"></a>

### 23. [Maximum Average Subarray I](https://leetcode.com/problems/maximum-average-subarray-i/)

Easy · **Must do** · All companies

Find the highest average over any k days in a row.

Reported: [Amazon, data scientist](https://prachub.com/companies/amazon/positions/data-scientist/categories/coding-and-algorithms) (asked as a 7-day rolling average).

<details><summary>Hint</summary>

Keep the sum of the window. Each step adds the new value and drops the one that left.

</details>

<details><summary>Answer</summary>

```python
class Solution:
    def findMaxAverage(self, nums, k):
        window = sum(nums[:k])
        best = window
        for i in range(k, len(nums)):
            window += nums[i] - nums[i - k]
            best = max(best, window)
        return best / k
```

O(n) time, O(1) space.

</details>

<a id="longest-substring-without-repeating-characters"></a>

### 24. [Longest Substring Without Repeating Characters](https://leetcode.com/problems/longest-substring-without-repeating-characters/)

Medium · **Must do** · All companies

Find the length of the longest stretch of text with no repeated letter.

Reported: [Amazon, data scientist](https://prachub.com/companies/amazon/positions/data-scientist/categories/coding-and-algorithms).

<details><summary>Hint</summary>

Remember where each letter was last seen. On a repeat, move the window start just past that position.

</details>

<details><summary>Answer</summary>

```python
class Solution:
    def lengthOfLongestSubstring(self, s):
        last = {}
        start = best = 0
        for i, c in enumerate(s):
            if c in last and last[c] >= start:
                start = last[c] + 1
            last[c] = i
            best = max(best, i - start + 1)
        return best
```

O(n) time, O(alphabet) space.

</details>

<a id="minimum-size-subarray-sum"></a>

### 25. [Minimum Size Subarray Sum](https://leetcode.com/problems/minimum-size-subarray-sum/)

Medium · **Must do** · All companies

Find the shortest continuous stretch whose sum reaches a target (positive numbers).

<details><summary>Hint</summary>

Add on the right until the target is reached, then shrink from the left as far as possible.

</details>

<details><summary>Answer</summary>

```python
class Solution:
    def minSubArrayLen(self, target, nums):
        left = total = 0
        best = float("inf")
        for right, x in enumerate(nums):
            total += x
            while total >= target:
                best = min(best, right - left + 1)
                total -= nums[left]
                left += 1
        return 0 if best == float("inf") else best
```

O(n) time, O(1) space.

</details>

<a id="maximum-points-you-can-obtain-from-cards"></a>

### 26. [Maximum Points You Can Obtain from Cards](https://leetcode.com/problems/maximum-points-you-can-obtain-from-cards/)

Medium · All companies

Take k cards, each time from the left or right end, for the highest total.

Reported: [Google, machine learning engineer, Bengaluru, 2019](https://leetcode.com/discuss/interview-experience/512591/google-machine-learning-engineer-bangalore-dec-2019-reject/).

<details><summary>Hint</summary>

Taking k from the ends leaves a middle window of n - k cards. Find the middle window with the smallest sum.

</details>

<details><summary>Answer</summary>

```python
class Solution:
    def maxScore(self, cardPoints, k):
        keep = len(cardPoints) - k
        window = sum(cardPoints[:keep])
        smallest = window
        for i in range(keep, len(cardPoints)):
            window += cardPoints[i] - cardPoints[i - keep]
            smallest = min(smallest, window)
        return sum(cardPoints) - smallest
```

O(n) time, O(1) space.

</details>

<a id="longest-repeating-character-replacement"></a>

### 27. [Longest Repeating Character Replacement](https://leetcode.com/problems/longest-repeating-character-replacement/)

Medium · All companies

Change at most k letters to get the longest run of one letter.

<details><summary>Hint</summary>

A window works when its size minus its most common letter count is at most k.

</details>

<details><summary>Answer</summary>

```python
from collections import defaultdict

class Solution:
    def characterReplacement(self, s, k):
        count = defaultdict(int)
        left = top = best = 0
        for right, c in enumerate(s):
            count[c] += 1
            top = max(top, count[c])
            while right - left + 1 - top > k:
                count[s[left]] -= 1
                left += 1
            best = max(best, right - left + 1)
        return best
```

O(n) time, O(26) space.

</details>

## Stack and queue

A stack remembers the most recent unfinished thing. Use it for brackets and for 'next bigger' questions.

Learn it first in [Book 5, Part 4](../../interviews/Book5_DSA/Book5_DSA_Part04.md).

<a id="valid-parentheses"></a>

### 28. [Valid Parentheses](https://leetcode.com/problems/valid-parentheses/)

Easy · **Must do** · All companies

Check whether every bracket is closed in the right order.

Reported: [Amazon, applied scientist](https://igotanoffer.com/en/advice/amazon-applied-scientist-interview).

<details><summary>Hint</summary>

Push opening brackets. Each closing bracket must match the one on top.

</details>

<details><summary>Answer</summary>

```python
class Solution:
    def isValid(self, s):
        match = {")": "(", "]": "[", "}": "{"}
        stack = []
        for c in s:
            if c in match:
                if not stack or stack.pop() != match[c]:
                    return False
            else:
                stack.append(c)
        return not stack
```

O(n) time, O(n) space.

</details>

<a id="next-greater-element-i"></a>

### 29. [Next Greater Element I](https://leetcode.com/problems/next-greater-element-i/)

Easy · **Must do** · All companies

For each number, find the first larger number to its right.

Reported: [Amazon, applied scientist intern, early 2025](https://leetcode.com/discuss/post/6975358/).

<details><summary>Hint</summary>

Keep a stack of numbers still waiting for something larger. A bigger number answers all smaller ones on top.

</details>

<details><summary>Answer</summary>

```python
class Solution:
    def nextGreaterElement(self, nums1, nums2):
        greater, stack = {}, []
        for x in nums2:
            while stack and stack[-1] < x:
                greater[stack.pop()] = x
            stack.append(x)
        return [greater.get(x, -1) for x in nums1]
```

O(n) time, O(n) space.

</details>

<a id="min-stack"></a>

### 30. [Min Stack](https://leetcode.com/problems/min-stack/)

Medium · **Must do** · Product companies and startups

Build a stack that can also return its smallest value instantly.

Reported: [Microsoft, senior applied scientist, posted April 2026](https://leetcode.com/discuss/post/7791470/microsoft-senior-applied-scientist-l63-i-jvy4/).

<details><summary>Hint</summary>

Store the current minimum together with every value pushed.

</details>

<details><summary>Answer</summary>

```python
class MinStack:
    def __init__(self):
        self.data = []                 # (value, minimum so far)

    def push(self, val):
        low = min(val, self.data[-1][1]) if self.data else val
        self.data.append((val, low))

    def pop(self):
        self.data.pop()

    def top(self):
        return self.data[-1][0]

    def getMin(self):
        return self.data[-1][1]
```

O(1) time per operation.

</details>

<a id="daily-temperatures"></a>

### 31. [Daily Temperatures](https://leetcode.com/problems/daily-temperatures/)

Medium · **Must do** · Product companies and startups

For each day, say how many days until a warmer one.

<details><summary>Hint</summary>

Same idea as Next Greater Element, but keep positions on the stack so you can subtract them.

</details>

<details><summary>Answer</summary>

```python
class Solution:
    def dailyTemperatures(self, temperatures):
        out = [0] * len(temperatures)
        waiting = []                   # positions of days without an answer
        for i, t in enumerate(temperatures):
            while waiting and temperatures[waiting[-1]] < t:
                j = waiting.pop()
                out[j] = i - j
            waiting.append(i)
        return out
```

O(n) time, O(n) space.

</details>

<a id="evaluate-reverse-polish-notation"></a>

### 32. [Evaluate Reverse Polish Notation](https://leetcode.com/problems/evaluate-reverse-polish-notation/)

Medium · Product companies and startups

Work out a formula where the operator comes after its two numbers.

<details><summary>Hint</summary>

Push numbers. On an operator, take the last two numbers, compute, and push the result back.

</details>

<details><summary>Answer</summary>

```python
class Solution:
    def evalRPN(self, tokens):
        stack = []
        for t in tokens:
            if t in "+-*/":
                b, a = stack.pop(), stack.pop()
                if t == "+":
                    stack.append(a + b)
                elif t == "-":
                    stack.append(a - b)
                elif t == "*":
                    stack.append(a * b)
                else:
                    stack.append(int(a / b))   # rounds toward zero
            else:
                stack.append(int(t))
        return stack[0]
```

O(n) time, O(n) space.

</details>

## Binary search

When things are sorted, or an answer can be tested as 'too small' or 'enough', cut the range in half each time.

Learn it first in [Book 5, Part 5](../../interviews/Book5_DSA/Book5_DSA_Part05.md).

<a id="binary-search"></a>

### 33. [Binary Search](https://leetcode.com/problems/binary-search/)

Easy · **Must do** · All companies

Find a value in a sorted list.

<details><summary>Hint</summary>

Compare the middle value with the target and throw away the half that cannot hold it.

</details>

<details><summary>Answer</summary>

```python
class Solution:
    def search(self, nums, target):
        low, high = 0, len(nums) - 1
        while low <= high:
            mid = (low + high) // 2
            if nums[mid] == target:
                return mid
            if nums[mid] < target:
                low = mid + 1
            else:
                high = mid - 1
        return -1
```

O(log n) time, O(1) space.

</details>

<a id="search-insert-position"></a>

### 34. [Search Insert Position](https://leetcode.com/problems/search-insert-position/)

Easy · **Must do** · All companies

Find a value in a sorted list, or the position where it should go.

Reported: [Amazon, data scientist](https://prachub.com/companies/amazon/positions/data-scientist/categories/coding-and-algorithms).

<details><summary>Hint</summary>

Look for the first position whose value is at least the target.

</details>

<details><summary>Answer</summary>

```python
class Solution:
    def searchInsert(self, nums, target):
        low, high = 0, len(nums)
        while low < high:
            mid = (low + high) // 2
            if nums[mid] < target:
                low = mid + 1
            else:
                high = mid
        return low
```

O(log n) time, O(1) space.

</details>

<a id="sqrtx"></a>

### 35. [Sqrt(x)](https://leetcode.com/problems/sqrtx/)

Easy · **Must do** · All companies

Compute the whole-number square root without a library.

Reported: [Uber, data scientist](https://prachub.com/companies/uber/positions/data-scientist/categories/coding-and-algorithms).

<details><summary>Hint</summary>

Search for the largest number whose square is not above x.

</details>

<details><summary>Answer</summary>

```python
class Solution:
    def mySqrt(self, x):
        low, high = 0, x
        while low < high:
            mid = (low + high + 1) // 2
            if mid * mid <= x:
                low = mid
            else:
                high = mid - 1
        return low
```

O(log x) time, O(1) space.

</details>

<a id="find-minimum-in-rotated-sorted-array"></a>

### 36. [Find Minimum in Rotated Sorted Array](https://leetcode.com/problems/find-minimum-in-rotated-sorted-array/)

Medium · **Must do** · Product companies and startups

A sorted list was cut and its two parts swapped. Find the smallest value.

<details><summary>Hint</summary>

If the middle is larger than the last value, the minimum is on the right. Otherwise it is at the middle or left.

</details>

<details><summary>Answer</summary>

```python
class Solution:
    def findMin(self, nums):
        low, high = 0, len(nums) - 1
        while low < high:
            mid = (low + high) // 2
            if nums[mid] > nums[high]:
                low = mid + 1
            else:
                high = mid
        return nums[low]
```

O(log n) time, O(1) space.

</details>

<a id="search-in-rotated-sorted-array"></a>

### 37. [Search in Rotated Sorted Array](https://leetcode.com/problems/search-in-rotated-sorted-array/)

Medium · **Must do** · Product companies and startups

Find a value in a sorted list that was cut and swapped.

Reported: [Microsoft, data scientist](https://prachub.com/companies/microsoft/positions/data-scientist/categories/coding-and-algorithms) (asked with duplicate values).

<details><summary>Hint</summary>

One half around the middle is always in normal order. Check whether the target lies in that half.

</details>

<details><summary>Answer</summary>

```python
class Solution:
    def search(self, nums, target):
        low, high = 0, len(nums) - 1
        while low <= high:
            mid = (low + high) // 2
            if nums[mid] == target:
                return mid
            if nums[low] <= nums[mid]:             # left half is in order
                if nums[low] <= target < nums[mid]:
                    high = mid - 1
                else:
                    low = mid + 1
            else:                                  # right half is in order
                if nums[mid] < target <= nums[high]:
                    low = mid + 1
                else:
                    high = mid - 1
        return -1
```

O(log n) time, O(1) space.

</details>

<a id="koko-eating-bananas"></a>

### 38. [Koko Eating Bananas](https://leetcode.com/problems/koko-eating-bananas/)

Medium · **Must do** · Product companies and startups

Find the slowest eating speed that still finishes all piles in time.

<details><summary>Hint</summary>

Search on the answer: try a middle speed, and check whether it is fast enough.

</details>

<details><summary>Answer</summary>

```python
class Solution:
    def minEatingSpeed(self, piles, h):
        low, high = 1, max(piles)
        while low < high:
            speed = (low + high) // 2
            hours = sum((p + speed - 1) // speed for p in piles)   # round up
            if hours <= h:
                high = speed
            else:
                low = speed + 1
        return low
```

O(n log max) time, O(1) space.

</details>

<a id="single-element-in-a-sorted-array"></a>

### 39. [Single Element in a Sorted Array](https://leetcode.com/problems/single-element-in-a-sorted-array/)

Medium · Product companies and startups

Every value appears twice except one. Find it in log time.

Reported: [Amazon, applied scientist](https://igotanoffer.com/en/advice/amazon-applied-scientist-interview).

<details><summary>Hint</summary>

Before the single value, pairs start at even positions. After it, they start at odd ones.

</details>

<details><summary>Answer</summary>

```python
class Solution:
    def singleNonDuplicate(self, nums):
        low, high = 0, len(nums) - 1
        while low < high:
            mid = (low + high) // 2
            if mid % 2 == 1:
                mid -= 1
            if nums[mid] == nums[mid + 1]:
                low = mid + 2
            else:
                high = mid
        return nums[low]
```

O(log n) time, O(1) space.

</details>

<a id="find-first-and-last-position-of-element-in-sorted-array"></a>

### 40. [Find First and Last Position of Element in Sorted Array](https://leetcode.com/problems/find-first-and-last-position-of-element-in-sorted-array/)

Medium · Product companies and startups

Find where a value starts and ends in a sorted list.

Reported: [Microsoft, data scientist](https://prachub.com/companies/microsoft/positions/data-scientist/categories/coding-and-algorithms) (asked as writing lower_bound).

<details><summary>Hint</summary>

Search for the first position of the target, then for the first position of target + 1.

</details>

<details><summary>Answer</summary>

```python
class Solution:
    def searchRange(self, nums, target):
        def first_at_least(x):
            low, high = 0, len(nums)
            while low < high:
                mid = (low + high) // 2
                if nums[mid] < x:
                    low = mid + 1
                else:
                    high = mid
            return low

        start = first_at_least(target)
        if start == len(nums) or nums[start] != target:
            return [-1, -1]
        return [start, first_at_least(target + 1) - 1]
```

O(log n) time, O(1) space.

</details>

## Linked lists

Draw the arrows on paper first. Most questions need two moving pointers or a dummy first node.

Learn it first in [Book 5, Part 6](../../interviews/Book5_DSA/Book5_DSA_Part06.md).

<a id="reverse-linked-list"></a>

### 41. [Reverse Linked List](https://leetcode.com/problems/reverse-linked-list/)

Easy · **Must do** · All companies

Turn a linked list around.

<details><summary>Hint</summary>

Walk through and point each node back at the previous one. Save the next node before you change the arrow.

</details>

<details><summary>Answer</summary>

```python
class Solution:
    def reverseList(self, head):
        previous = None
        while head:
            following = head.next
            head.next = previous
            previous = head
            head = following
        return previous
```

O(n) time, O(1) space.

</details>

<a id="merge-two-sorted-lists"></a>

### 42. [Merge Two Sorted Lists](https://leetcode.com/problems/merge-two-sorted-lists/)

Easy · **Must do** · All companies

Join two sorted linked lists into one sorted list.

<details><summary>Hint</summary>

Start from a dummy node and always attach the smaller front node.

</details>

<details><summary>Answer</summary>

```python
class Solution:
    def mergeTwoLists(self, list1, list2):
        dummy = tail = ListNode()
        while list1 and list2:
            if list1.val <= list2.val:
                tail.next, list1 = list1, list1.next
            else:
                tail.next, list2 = list2, list2.next
            tail = tail.next
        tail.next = list1 or list2
        return dummy.next
```

O(m + n) time, O(1) space.

</details>

<a id="linked-list-cycle"></a>

### 43. [Linked List Cycle](https://leetcode.com/problems/linked-list-cycle/)

Easy · **Must do** · All companies

Check whether a linked list loops back on itself.

<details><summary>Hint</summary>

Move one pointer by one step and another by two. If there is a loop, they meet.

</details>

<details><summary>Answer</summary>

```python
class Solution:
    def hasCycle(self, head):
        slow = fast = head
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
            if slow is fast:
                return True
        return False
```

O(n) time, O(1) space.

</details>

<a id="middle-of-the-linked-list"></a>

### 44. [Middle of the Linked List](https://leetcode.com/problems/middle-of-the-linked-list/)

Easy · All companies

Find the middle node.

<details><summary>Hint</summary>

When the fast pointer reaches the end, the slow one is in the middle.

</details>

<details><summary>Answer</summary>

```python
class Solution:
    def middleNode(self, head):
        slow = fast = head
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
        return slow
```

O(n) time, O(1) space.

</details>

<a id="remove-nth-node-from-end-of-list"></a>

### 45. [Remove Nth Node From End of List](https://leetcode.com/problems/remove-nth-node-from-end-of-list/)

Medium · **Must do** · Product companies and startups

Delete the nth node counted from the end, in one pass.

<details><summary>Hint</summary>

Send one pointer n steps ahead. When it reaches the end, the other is just before the node to delete.

</details>

<details><summary>Answer</summary>

```python
class Solution:
    def removeNthFromEnd(self, head, n):
        dummy = ListNode(0, head)
        ahead = behind = dummy
        for _ in range(n):
            ahead = ahead.next
        while ahead.next:
            ahead = ahead.next
            behind = behind.next
        behind.next = behind.next.next
        return dummy.next
```

O(n) time, O(1) space.

</details>

<a id="lru-cache"></a>

### 46. [LRU Cache](https://leetcode.com/problems/lru-cache/)

Medium · **Must do** · Product companies and startups

Build a cache that forgets the item used longest ago when it is full.

<details><summary>Hint</summary>

Python's OrderedDict keeps the order. Move an item to the end on every use and drop from the front.

</details>

<details><summary>Answer</summary>

```python
from collections import OrderedDict

class LRUCache:
    def __init__(self, capacity):
        self.capacity = capacity
        self.data = OrderedDict()

    def get(self, key):
        if key not in self.data:
            return -1
        self.data.move_to_end(key)
        return self.data[key]

    def put(self, key, value):
        self.data[key] = value
        self.data.move_to_end(key)
        if len(self.data) > self.capacity:
            self.data.popitem(last=False)
```

O(1) time per operation.

</details>

## Trees

Most tree answers are a short function that calls itself on the left and right child and combines the two results.

Learn it first in [Book 5, Part 7](../../interviews/Book5_DSA/Book5_DSA_Part07.md).

<a id="maximum-depth-of-binary-tree"></a>

### 47. [Maximum Depth of Binary Tree](https://leetcode.com/problems/maximum-depth-of-binary-tree/)

Easy · **Must do** · All companies

Count the levels of a tree.

<details><summary>Hint</summary>

The depth is 1 plus the deeper of the two sides. An empty tree has depth 0.

</details>

<details><summary>Answer</summary>

```python
class Solution:
    def maxDepth(self, root):
        if not root:
            return 0
        return 1 + max(self.maxDepth(root.left), self.maxDepth(root.right))
```

O(n) time, O(height) space.

</details>

<a id="invert-binary-tree"></a>

### 48. [Invert Binary Tree](https://leetcode.com/problems/invert-binary-tree/)

Easy · **Must do** · All companies

Mirror a tree, so left and right swap everywhere.

Reported: [Google, data scientist](https://igotanoffer.com/blogs/tech/google-data-science-interview).

<details><summary>Hint</summary>

Swap the two children, then do the same inside each of them.

</details>

<details><summary>Answer</summary>

```python
class Solution:
    def invertTree(self, root):
        if root:
            root.left, root.right = self.invertTree(root.right), self.invertTree(root.left)
        return root
```

O(n) time, O(height) space.

</details>

<a id="diameter-of-binary-tree"></a>

### 49. [Diameter of Binary Tree](https://leetcode.com/problems/diameter-of-binary-tree/)

Easy · **Must do** · All companies

Find the longest path between any two nodes, counted in edges.

Reported: [Meta, data scientist](https://prachub.com/companies/meta/positions/data-scientist/categories/coding-and-algorithms).

<details><summary>Hint</summary>

At each node the longest path through it is left depth + right depth. Return the depth upward and keep the best path on the side.

</details>

<details><summary>Answer</summary>

```python
class Solution:
    def diameterOfBinaryTree(self, root):
        best = 0

        def depth(node):
            nonlocal best
            if not node:
                return 0
            left, right = depth(node.left), depth(node.right)
            best = max(best, left + right)
            return 1 + max(left, right)

        depth(root)
        return best
```

O(n) time, O(height) space.

</details>

<a id="same-tree"></a>

### 50. [Same Tree](https://leetcode.com/problems/same-tree/)

Easy · All companies

Check whether two trees are identical.

<details><summary>Hint</summary>

The roots must match, and then both pairs of children must match too.

</details>

<details><summary>Answer</summary>

```python
class Solution:
    def isSameTree(self, p, q):
        if not p or not q:
            return p is q
        return (p.val == q.val and self.isSameTree(p.left, q.left)
                and self.isSameTree(p.right, q.right))
```

O(n) time, O(height) space.

</details>

<a id="symmetric-tree"></a>

### 51. [Symmetric Tree](https://leetcode.com/problems/symmetric-tree/)

Easy · All companies

Check whether a tree is a mirror image of itself.

<details><summary>Hint</summary>

Compare the outer children with each other and the inner children with each other.

</details>

<details><summary>Answer</summary>

```python
class Solution:
    def isSymmetric(self, root):
        def mirror(a, b):
            if not a or not b:
                return a is b
            return (a.val == b.val and mirror(a.left, b.right)
                    and mirror(a.right, b.left))

        return mirror(root, root)
```

O(n) time, O(height) space.

</details>

<a id="binary-tree-level-order-traversal"></a>

### 52. [Binary Tree Level Order Traversal](https://leetcode.com/problems/binary-tree-level-order-traversal/)

Medium · **Must do** · Product companies and startups

List the tree values level by level.

Reported: [Microsoft, data scientist](https://prachub.com/companies/microsoft/positions/data-scientist/categories/coding-and-algorithms) (asked as printing an org chart by level).

<details><summary>Hint</summary>

Use a queue. Each round takes out exactly the nodes of one level and adds their children.

</details>

<details><summary>Answer</summary>

```python
from collections import deque

class Solution:
    def levelOrder(self, root):
        out = []
        queue = deque([root] if root else [])
        while queue:
            level = []
            for _ in range(len(queue)):
                node = queue.popleft()
                level.append(node.val)
                if node.left:
                    queue.append(node.left)
                if node.right:
                    queue.append(node.right)
            out.append(level)
        return out
```

O(n) time, O(n) space.

</details>

<a id="validate-binary-search-tree"></a>

### 53. [Validate Binary Search Tree](https://leetcode.com/problems/validate-binary-search-tree/)

Medium · **Must do** · Product companies and startups

Check that every left value is smaller and every right value is larger, for the whole tree.

<details><summary>Hint</summary>

Pass down the allowed range. Comparing a node only with its own children is the usual mistake.

</details>

<details><summary>Answer</summary>

```python
class Solution:
    def isValidBST(self, root):
        def ok(node, low, high):
            if not node:
                return True
            if not low < node.val < high:
                return False
            return ok(node.left, low, node.val) and ok(node.right, node.val, high)

        return ok(root, float("-inf"), float("inf"))
```

O(n) time, O(height) space.

</details>

<a id="lowest-common-ancestor-of-a-binary-tree"></a>

### 54. [Lowest Common Ancestor of a Binary Tree](https://leetcode.com/problems/lowest-common-ancestor-of-a-binary-tree/)

Medium · **Must do** · Product companies and startups

Find the deepest node that has both given nodes below it.

<details><summary>Hint</summary>

Search both sides. If each side finds one node, the current node is the answer.

</details>

<details><summary>Answer</summary>

```python
class Solution:
    def lowestCommonAncestor(self, root, p, q):
        if root is None or root is p or root is q:
            return root
        left = self.lowestCommonAncestor(root.left, p, q)
        right = self.lowestCommonAncestor(root.right, p, q)
        if left and right:
            return root
        return left or right
```

O(n) time, O(height) space.

</details>

<a id="kth-smallest-element-in-a-bst"></a>

### 55. [Kth Smallest Element in a BST](https://leetcode.com/problems/kth-smallest-element-in-a-bst/)

Medium · Product companies and startups

Find the kth smallest value in a binary search tree.

<details><summary>Hint</summary>

Reading a BST left, node, right gives sorted order. Stop at the kth value.

</details>

<details><summary>Answer</summary>

```python
class Solution:
    def kthSmallest(self, root, k):
        stack = []
        while True:
            while root:
                stack.append(root)
                root = root.left
            root = stack.pop()
            k -= 1
            if k == 0:
                return root.val
            root = root.right
```

O(height + k) time.

</details>

<a id="binary-tree-zigzag-level-order-traversal"></a>

### 56. [Binary Tree Zigzag Level Order Traversal](https://leetcode.com/problems/binary-tree-zigzag-level-order-traversal/)

Medium · Product companies and startups

List the levels, reading left to right and right to left in turn.

Reported: [Amazon, applied scientist intern, early 2025](https://leetcode.com/discuss/post/6975358/).

<details><summary>Hint</summary>

Do the normal level order and reverse every second level.

</details>

<details><summary>Answer</summary>

```python
class Solution:
    def zigzagLevelOrder(self, root):
        out, level = [], [root] if root else []
        while level:
            values = [node.val for node in level]
            out.append(values if len(out) % 2 == 0 else values[::-1])
            level = [child for node in level
                     for child in (node.left, node.right) if child]
        return out
```

O(n) time, O(n) space.

</details>

## Heaps and top k

A heap always gives you the smallest item fast. Use it when you need the best k items, not a full sort.

Learn it first in [Book 5, Part 8](../../interviews/Book5_DSA/Book5_DSA_Part08.md).

<a id="kth-largest-element-in-a-stream"></a>

### 57. [Kth Largest Element in a Stream](https://leetcode.com/problems/kth-largest-element-in-a-stream/)

Easy · **Must do** · All companies

Numbers keep arriving. Always know the kth largest so far.

<details><summary>Hint</summary>

Keep a heap with only the k largest numbers. Its smallest item is the answer.

</details>

<details><summary>Answer</summary>

```python
import heapq

class KthLargest:
    def __init__(self, k, nums):
        self.k = k
        self.heap = []
        for x in nums:
            self.add(x)

    def add(self, val):
        heapq.heappush(self.heap, val)
        if len(self.heap) > self.k:
            heapq.heappop(self.heap)
        return self.heap[0]
```

O(log k) time per number.

</details>

<a id="kth-largest-element-in-an-array"></a>

### 58. [Kth Largest Element in an Array](https://leetcode.com/problems/kth-largest-element-in-an-array/)

Medium · **Must do** · Product companies and startups

Find the kth largest number without sorting everything.

Reported: [Amazon, data scientist intern, 2022](https://leetcode.com/discuss/interview-experience/1728249/); [Meta, data scientist](https://prachub.com/companies/meta/positions/data-scientist/categories/coding-and-algorithms) (asked with Quickselect).

<details><summary>Hint</summary>

Keep a heap of the k largest. Know the name Quickselect too: it partitions like quicksort and averages O(n).

</details>

<details><summary>Answer</summary>

```python
import heapq

class Solution:
    def findKthLargest(self, nums, k):
        heap = nums[:k]
        heapq.heapify(heap)
        for x in nums[k:]:
            if x > heap[0]:
                heapq.heapreplace(heap, x)
        return heap[0]
```

O(n log k) time, O(k) space.

</details>

<a id="k-closest-points-to-origin"></a>

### 59. [K Closest Points to Origin](https://leetcode.com/problems/k-closest-points-to-origin/)

Medium · **Must do** · Product companies and startups

Return the k points nearest to (0, 0).

<details><summary>Hint</summary>

Rank by x^2 + y^2. The square root changes nothing in the order, so skip it.

</details>

<details><summary>Answer</summary>

```python
import heapq

class Solution:
    def kClosest(self, points, k):
        return heapq.nsmallest(k, points, key=lambda p: p[0] ** 2 + p[1] ** 2)
```

O(n log k) time.

</details>

## Intervals and greedy

Sort by start time first. Then each interval only needs to be compared with the previous one.

Learn it first in [Book 5, Part 8](../../interviews/Book5_DSA/Book5_DSA_Part08.md).

<a id="summary-ranges"></a>

### 60. [Summary Ranges](https://leetcode.com/problems/summary-ranges/)

Easy · All companies

Turn a sorted list like 0,1,2,4,5 into ranges like 0->2 and 4->5.

<details><summary>Hint</summary>

Remember where the run started and close it when the next number is not one higher.

</details>

<details><summary>Answer</summary>

```python
class Solution:
    def summaryRanges(self, nums):
        out = []
        for i, x in enumerate(nums):
            if i == 0 or x != nums[i - 1] + 1:
                start = x
            if i == len(nums) - 1 or nums[i + 1] != x + 1:
                out.append(str(start) if start == x else f"{start}->{x}")
        return out
```

O(n) time.

</details>

<a id="merge-intervals"></a>

### 61. [Merge Intervals](https://leetcode.com/problems/merge-intervals/)

Medium · **Must do** · Product companies and startups

Join time ranges that overlap.

Reported: [Microsoft, senior applied scientist, posted April 2026](https://leetcode.com/discuss/post/7791470/microsoft-senior-applied-scientist-l63-i-jvy4/); [Amazon, data scientist](https://prachub.com/companies/amazon/positions/data-scientist/categories/coding-and-algorithms); [Uber, data scientist](https://prachub.com/companies/uber/positions/data-scientist/categories/coding-and-algorithms) (asked with a gap of up to 15).

<details><summary>Hint</summary>

Sort by start. If the next range starts before the last one ends, extend the last one.

</details>

<details><summary>Answer</summary>

```python
class Solution:
    def merge(self, intervals):
        out = []
        for start, end in sorted(intervals):
            if out and start <= out[-1][1]:
                out[-1][1] = max(out[-1][1], end)
            else:
                out.append([start, end])
        return out
```

O(n log n) time.

</details>

<a id="car-pooling"></a>

### 62. [Car Pooling](https://leetcode.com/problems/car-pooling/)

Medium · **Must do** · Product companies and startups

Check whether one car has enough seats for all trips.

Reported: [Uber, data scientist](https://prachub.com/companies/uber/positions/data-scientist/categories/coding-and-algorithms) (asked as 'can one car serve all riders' and as most trips at once).

<details><summary>Hint</summary>

Add passengers at the start point, remove them at the end point, and watch the running total.

</details>

<details><summary>Answer</summary>

```python
class Solution:
    def carPooling(self, trips, capacity):
        changes = []
        for people, start, end in trips:
            changes.append((start, people))
            changes.append((end, -people))
        load = 0
        for _, change in sorted(changes):    # drop-offs sort before pick-ups
            load += change
            if load > capacity:
                return False
        return True
```

O(n log n) time.

</details>

<a id="jump-game"></a>

### 63. [Jump Game](https://leetcode.com/problems/jump-game/)

Medium · **Must do** · Product companies and startups

Each number is your longest jump from there. Can you reach the end?

<details><summary>Hint</summary>

Track the farthest position you can reach. If you ever stand beyond it, the answer is no.

</details>

<details><summary>Answer</summary>

```python
class Solution:
    def canJump(self, nums):
        reach = 0
        for i, jump in enumerate(nums):
            if i > reach:
                return False
            reach = max(reach, i + jump)
        return True
```

O(n) time, O(1) space.

</details>

<a id="insert-interval"></a>

### 64. [Insert Interval](https://leetcode.com/problems/insert-interval/)

Medium · Product companies and startups

Add one range to a sorted list of ranges and merge where needed.

<details><summary>Hint</summary>

Copy the ranges before it, merge the ones that touch it, then copy the rest.

</details>

<details><summary>Answer</summary>

```python
class Solution:
    def insert(self, intervals, newInterval):
        start, end = newInterval
        before = [r for r in intervals if r[1] < start]
        after = [r for r in intervals if r[0] > end]
        for a, b in intervals[len(before):len(intervals) - len(after)]:
            start, end = min(start, a), max(end, b)
        return before + [[start, end]] + after
```

O(n) time.

</details>

<a id="non-overlapping-intervals"></a>

### 65. [Non-overlapping Intervals](https://leetcode.com/problems/non-overlapping-intervals/)

Medium · Product companies and startups

Remove as few ranges as possible so none overlap.

<details><summary>Hint</summary>

Sort by end time and always keep the range that finishes first.

</details>

<details><summary>Answer</summary>

```python
class Solution:
    def eraseOverlapIntervals(self, intervals):
        removed, last_end = 0, float("-inf")
        for start, end in sorted(intervals, key=lambda r: r[1]):
            if start >= last_end:
                last_end = end
            else:
                removed += 1
        return removed
```

O(n log n) time.

</details>

## Graphs and grids

A grid is a graph too. Mark every place you visit. BFS (a queue) gives the shortest path, DFS explores everything.

Learn it first in [Book 5, Part 9](../../interviews/Book5_DSA/Book5_DSA_Part09.md).

<a id="flood-fill"></a>

### 66. [Flood Fill](https://leetcode.com/problems/flood-fill/)

Easy · **Must do** · All companies

Recolour a connected area of a picture, like the paint bucket tool.

<details><summary>Hint</summary>

Start at the pixel and spread to the four neighbours of the same colour.

</details>

<details><summary>Answer</summary>

```python
class Solution:
    def floodFill(self, image, sr, sc, color):
        old = image[sr][sc]
        if old == color:
            return image
        stack = [(sr, sc)]
        while stack:
            r, c = stack.pop()
            if 0 <= r < len(image) and 0 <= c < len(image[0]) and image[r][c] == old:
                image[r][c] = color
                stack += [(r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)]
        return image
```

O(cells) time.

</details>

<a id="find-if-path-exists-in-graph"></a>

### 67. [Find if Path Exists in Graph](https://leetcode.com/problems/find-if-path-exists-in-graph/)

Easy · All companies

Check whether two points in a network are connected.

<details><summary>Hint</summary>

Build a neighbour list, then walk from the start with a queue.

</details>

<details><summary>Answer</summary>

```python
from collections import defaultdict, deque

class Solution:
    def validPath(self, n, edges, source, destination):
        near = defaultdict(list)
        for a, b in edges:
            near[a].append(b)
            near[b].append(a)
        seen, queue = {source}, deque([source])
        while queue:
            node = queue.popleft()
            if node == destination:
                return True
            for other in near[node]:
                if other not in seen:
                    seen.add(other)
                    queue.append(other)
        return False
```

O(nodes + edges) time.

</details>

<a id="number-of-islands"></a>

### 68. [Number of Islands](https://leetcode.com/problems/number-of-islands/)

Medium · **Must do** · Product companies and startups

Count the separate groups of land cells in a map.

<details><summary>Hint</summary>

Each time you find unvisited land, count one island and erase all land connected to it.

</details>

<details><summary>Answer</summary>

```python
class Solution:
    def numIslands(self, grid):
        rows, cols, islands = len(grid), len(grid[0]), 0
        for r in range(rows):
            for c in range(cols):
                if grid[r][c] != "1":
                    continue
                islands += 1
                stack = [(r, c)]
                while stack:
                    y, x = stack.pop()
                    if 0 <= y < rows and 0 <= x < cols and grid[y][x] == "1":
                        grid[y][x] = "0"
                        stack += [(y + 1, x), (y - 1, x), (y, x + 1), (y, x - 1)]
        return islands
```

O(cells) time.

</details>

<a id="number-of-provinces"></a>

### 69. [Number of Provinces](https://leetcode.com/problems/number-of-provinces/)

Medium · **Must do** · Product companies and startups

Count the groups of cities that are linked to each other.

Reported: [Amazon, applied scientist](https://igotanoffer.com/en/advice/amazon-applied-scientist-interview) (asked as connected components).

<details><summary>Hint</summary>

Same idea as islands: start from every unvisited city and mark all cities it can reach.

</details>

<details><summary>Answer</summary>

```python
class Solution:
    def findCircleNum(self, isConnected):
        n, seen, groups = len(isConnected), set(), 0
        for city in range(n):
            if city in seen:
                continue
            groups += 1
            stack = [city]
            while stack:
                a = stack.pop()
                if a not in seen:
                    seen.add(a)
                    stack += [b for b in range(n) if isConnected[a][b]]
        return groups
```

O(n^2) time.

</details>

<a id="shortest-path-in-binary-matrix"></a>

### 70. [Shortest Path in Binary Matrix](https://leetcode.com/problems/shortest-path-in-binary-matrix/)

Medium · **Must do** · Product companies and startups

Find the shortest way from the top-left to the bottom-right through empty cells, moving in 8 directions.

Reported: [Amazon, data scientist](https://prachub.com/companies/amazon/positions/data-scientist/categories/coding-and-algorithms); [Amazon, applied scientist](https://igotanoffer.com/en/advice/amazon-applied-scientist-interview) (asked as a path through a maze).

<details><summary>Hint</summary>

BFS spreads one step at a time, so the first time you reach the end is the shortest path.

</details>

<details><summary>Answer</summary>

```python
from collections import deque

class Solution:
    def shortestPathBinaryMatrix(self, grid):
        n = len(grid)
        if grid[0][0] or grid[-1][-1]:
            return -1
        queue, seen = deque([(0, 0, 1)]), {(0, 0)}
        while queue:
            r, c, steps = queue.popleft()
            if r == c == n - 1:
                return steps
            for dr in (-1, 0, 1):
                for dc in (-1, 0, 1):
                    y, x = r + dr, c + dc
                    if 0 <= y < n and 0 <= x < n and not grid[y][x] and (y, x) not in seen:
                        seen.add((y, x))
                        queue.append((y, x, steps + 1))
        return -1
```

O(cells) time.

</details>

<a id="course-schedule"></a>

### 71. [Course Schedule](https://leetcode.com/problems/course-schedule/)

Medium · **Must do** · Product companies and startups

Courses depend on other courses. Can all of them be finished?

Reported: [Meesho, data scientist 1, Bengaluru, April 2025](https://leetcode.com/discuss/interview-experience/6746173/) (asked as the most libraries you can install).

<details><summary>Hint</summary>

Take courses with nothing left to wait for, and free the ones behind them. If some remain, there is a loop.

</details>

<details><summary>Answer</summary>

```python
from collections import defaultdict, deque

class Solution:
    def canFinish(self, numCourses, prerequisites):
        opens = defaultdict(list)
        waiting = [0] * numCourses
        for course, before in prerequisites:
            opens[before].append(course)
            waiting[course] += 1
        ready = deque(c for c in range(numCourses) if waiting[c] == 0)
        done = 0
        while ready:
            done += 1
            for course in opens[ready.popleft()]:
                waiting[course] -= 1
                if waiting[course] == 0:
                    ready.append(course)
        return done == numCourses
```

O(courses + links) time.

</details>

<a id="rotting-oranges"></a>

### 72. [Rotting Oranges](https://leetcode.com/problems/rotting-oranges/)

Medium · Product companies and startups

Rot spreads to neighbours every minute. How long until all oranges are rotten?

<details><summary>Hint</summary>

Put all rotten oranges in the queue at the start and let BFS count the minutes.

</details>

<details><summary>Answer</summary>

```python
from collections import deque

class Solution:
    def orangesRotting(self, grid):
        rows, cols = len(grid), len(grid[0])
        queue, fresh, minutes = deque(), 0, 0
        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == 2:
                    queue.append((r, c, 0))
                elif grid[r][c] == 1:
                    fresh += 1
        while queue:
            r, c, minutes = queue.popleft()
            for y, x in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
                if 0 <= y < rows and 0 <= x < cols and grid[y][x] == 1:
                    grid[y][x] = 2
                    fresh -= 1
                    queue.append((y, x, minutes + 1))
        return -1 if fresh else minutes
```

O(cells) time.

</details>

## Dynamic programming

Write down what the smaller answer means, then build the bigger answer from it. Start with a slow recursive version.

Learn it first in [Book 5, Part 10](../../interviews/Book5_DSA/Book5_DSA_Part10.md).

<a id="fibonacci-number"></a>

### 73. [Fibonacci Number](https://leetcode.com/problems/fibonacci-number/)

Easy · **Must do** · All companies

Compute the nth Fibonacci number efficiently.

Reported: [Google, data scientist](https://prachub.com/companies/google/positions/data-scientist/categories/coding-and-algorithms).

<details><summary>Hint</summary>

You only ever need the last two values.

</details>

<details><summary>Answer</summary>

```python
class Solution:
    def fib(self, n):
        a, b = 0, 1
        for _ in range(n):
            a, b = b, a + b
        return a
```

O(n) time, O(1) space.

</details>

<a id="climbing-stairs"></a>

### 74. [Climbing Stairs](https://leetcode.com/problems/climbing-stairs/)

Easy · **Must do** · All companies

Count the ways to climb n steps, taking 1 or 2 at a time.

Reported: [Amazon's own sample question for applied scientists](https://atoz.amazon/en-us/jobs/hiring-process/interview-prep/applied-scientist); [Tiger Analytics, analyst and data science track](https://interviewquestions.app/tiger-analytics/interview-experience/); [Squarepoint, with a given set of step sizes](https://prachub.com/positions/data-scientist/categories/coding-and-algorithms).

<details><summary>Hint</summary>

You arrive from one step below or two steps below, so add those two counts.

</details>

<details><summary>Answer</summary>

```python
class Solution:
    def climbStairs(self, n):
        one_below, two_below = 1, 1
        for _ in range(n - 1):
            one_below, two_below = one_below + two_below, one_below
        return one_below
```

O(n) time, O(1) space.

</details>

<a id="min-cost-climbing-stairs"></a>

### 75. [Min Cost Climbing Stairs](https://leetcode.com/problems/min-cost-climbing-stairs/)

Easy · All companies

Each step has a cost. Reach the top as cheaply as possible.

<details><summary>Hint</summary>

The cost to stand on a step is its own cost plus the cheaper of the two steps before it.

</details>

<details><summary>Answer</summary>

```python
class Solution:
    def minCostClimbingStairs(self, cost):
        a = b = 0
        for c in cost:
            a, b = b, c + min(a, b)
        return min(a, b)
```

O(n) time, O(1) space.

</details>

<a id="maximum-subarray"></a>

### 76. [Maximum Subarray](https://leetcode.com/problems/maximum-subarray/)

Medium · **Must do** · All companies

Find the continuous stretch with the largest sum.

Reported: [Akuna Capital question on DataLemur](https://datalemur.com/questions); Mastercard Pune, in [Book 7 in this repo](../../interviews/Book7_Companies/).

<details><summary>Hint</summary>

At each number, either extend the previous stretch or start again here, whichever is larger.

</details>

<details><summary>Answer</summary>

```python
class Solution:
    def maxSubArray(self, nums):
        best = current = nums[0]
        for x in nums[1:]:
            current = max(x, current + x)
            best = max(best, current)
        return best
```

O(n) time, O(1) space.

</details>

<a id="house-robber"></a>

### 77. [House Robber](https://leetcode.com/problems/house-robber/)

Medium · **Must do** · Product companies and startups

Pick numbers with the largest total, never two next to each other.

Reported: [Amazon, applied scientist](https://igotanoffer.com/en/advice/amazon-applied-scientist-interview).

<details><summary>Hint</summary>

For each house: skip it and keep the best so far, or take it plus the best from two houses back.

</details>

<details><summary>Answer</summary>

```python
class Solution:
    def rob(self, nums):
        two_back = one_back = 0
        for money in nums:
            two_back, one_back = one_back, max(one_back, two_back + money)
        return one_back
```

O(n) time, O(1) space.

</details>

<a id="coin-change"></a>

### 78. [Coin Change](https://leetcode.com/problems/coin-change/)

Medium · **Must do** · Product companies and startups

Make an amount with as few coins as possible.

Reported: [Amazon question on DataLemur](https://datalemur.com/questions).

<details><summary>Hint</summary>

The best way for an amount is 1 coin plus the best way for the amount without that coin.

</details>

<details><summary>Answer</summary>

```python
class Solution:
    def coinChange(self, coins, amount):
        best = [0] + [float("inf")] * amount
        for total in range(1, amount + 1):
            for coin in coins:
                if coin <= total:
                    best[total] = min(best[total], best[total - coin] + 1)
        return -1 if best[amount] == float("inf") else best[amount]
```

O(amount * coins) time.

</details>

<a id="unique-paths"></a>

### 79. [Unique Paths](https://leetcode.com/problems/unique-paths/)

Medium · **Must do** · Product companies and startups

Count the ways through a grid, moving only right or down.

<details><summary>Hint</summary>

Each cell is reached from above or from the left, so add those two counts.

</details>

<details><summary>Answer</summary>

```python
class Solution:
    def uniquePaths(self, m, n):
        row = [1] * n
        for _ in range(m - 1):
            for c in range(1, n):
                row[c] += row[c - 1]
        return row[-1]
```

O(m * n) time, O(n) space.

</details>

<a id="longest-increasing-subsequence"></a>

### 80. [Longest Increasing Subsequence](https://leetcode.com/problems/longest-increasing-subsequence/)

Medium · Product companies and startups

Find the longest rising sequence, where you may skip numbers.

<details><summary>Hint</summary>

The best sequence ending here is 1 plus the best one ending at any earlier smaller number.

</details>

<details><summary>Answer</summary>

```python
class Solution:
    def lengthOfLIS(self, nums):
        best = [1] * len(nums)
        for i in range(len(nums)):
            for j in range(i):
                if nums[j] < nums[i]:
                    best[i] = max(best[i], best[j] + 1)
        return max(best)
```

O(n^2) time, O(n) space.

</details>

<a id="longest-common-subsequence"></a>

### 81. [Longest Common Subsequence](https://leetcode.com/problems/longest-common-subsequence/)

Medium · Product companies and startups

Find the length of the longest sequence of letters that two words share in order.

<details><summary>Hint</summary>

If the letters match, add 1 to the answer without them. Otherwise take the better of dropping one letter.

</details>

<details><summary>Answer</summary>

```python
class Solution:
    def longestCommonSubsequence(self, text1, text2):
        previous = [0] * (len(text2) + 1)
        for a in text1:
            row = [0]
            for j, b in enumerate(text2):
                row.append(previous[j] + 1 if a == b else max(previous[j + 1], row[j]))
            previous = row
        return previous[-1]
```

O(m * n) time.

</details>

<a id="word-break"></a>

### 82. [Word Break](https://leetcode.com/problems/word-break/)

Medium · Product companies and startups

Check whether a text can be cut into words from a list.

Reported: [Visa, senior data scientist, Bengaluru, posted July 2025](https://leetcode.com/discuss/post/6937441/visa-coding-round-bengaluru-senior-data-t3zk2/) (asked with CamelCase names).

<details><summary>Hint</summary>

A position is reachable if some earlier reachable position plus a word ends there.

</details>

<details><summary>Answer</summary>

```python
class Solution:
    def wordBreak(self, s, wordDict):
        reachable = [True] + [False] * len(s)
        for end in range(1, len(s) + 1):
            for w in wordDict:
                if end >= len(w) and reachable[end - len(w)] and s[end - len(w):end] == w:
                    reachable[end] = True
                    break
        return reachable[-1]
```

O(n * words) time.

</details>

<a id="edit-distance"></a>

### 83. [Edit Distance](https://leetcode.com/problems/edit-distance/)

Medium · Product companies and startups

Count the fewest letter changes that turn one word into another.

<details><summary>Hint</summary>

If the letters match, nothing to pay. Otherwise pay 1 for the best of insert, delete or replace.

</details>

<details><summary>Answer</summary>

```python
class Solution:
    def minDistance(self, word1, word2):
        previous = list(range(len(word2) + 1))
        for i, a in enumerate(word1, 1):
            row = [i]
            for j, b in enumerate(word2, 1):
                if a == b:
                    row.append(previous[j - 1])
                else:
                    row.append(1 + min(previous[j - 1], previous[j], row[j - 1]))
            previous = row
        return previous[-1]
```

O(m * n) time.

</details>

<a id="longest-palindromic-substring"></a>

### 84. [Longest Palindromic Substring](https://leetcode.com/problems/longest-palindromic-substring/)

Medium · Product companies and startups

Find the longest stretch of text that reads the same both ways.

<details><summary>Hint</summary>

Grow outward from every centre. A centre can be one letter or a gap between two.

</details>

<details><summary>Answer</summary>

```python
class Solution:
    def longestPalindrome(self, s):
        best = ""
        for centre in range(len(s)):
            for left, right in ((centre, centre), (centre, centre + 1)):
                while left >= 0 and right < len(s) and s[left] == s[right]:
                    left -= 1
                    right += 1
                if right - left - 1 > len(best):
                    best = s[left + 1:right]
        return best
```

O(n^2) time, O(1) space.

</details>

## Backtracking

Try a choice, go deeper, then undo the choice. The same small template solves all of these.

Learn it first in [Book 5, Part 12](../../interviews/Book5_DSA/Book5_DSA_Part12.md).

<a id="subsets"></a>

### 85. [Subsets](https://leetcode.com/problems/subsets/)

Medium · **Must do** · Product companies and startups

List every possible subset of a set.

<details><summary>Hint</summary>

For each number there are two choices: leave it out or put it in.

</details>

<details><summary>Answer</summary>

```python
class Solution:
    def subsets(self, nums):
        out = [[]]
        for x in nums:
            out += [group + [x] for group in out]
        return out
```

O(n * 2^n) time.

</details>

<a id="permutations"></a>

### 86. [Permutations](https://leetcode.com/problems/permutations/)

Medium · Product companies and startups

List every possible order of the numbers.

<details><summary>Hint</summary>

Pick each remaining number as the next one, solve the rest, then undo the pick.

</details>

<details><summary>Answer</summary>

```python
class Solution:
    def permute(self, nums):
        out = []

        def build(path, rest):
            if not rest:
                out.append(path)
            for i in range(len(rest)):
                build(path + [rest[i]], rest[:i] + rest[i + 1:])

        build([], nums)
        return out
```

O(n * n!) time.

</details>

<a id="combination-sum"></a>

### 87. [Combination Sum](https://leetcode.com/problems/combination-sum/)

Medium · Product companies and startups

Find all groups of numbers that add up to a target. Numbers can repeat.

<details><summary>Hint</summary>

Move through the numbers in order, so the same group is never built twice.

</details>

<details><summary>Answer</summary>

```python
class Solution:
    def combinationSum(self, candidates, target):
        out = []

        def build(start, path, left):
            if left == 0:
                out.append(path)
            for i in range(start, len(candidates)):
                if candidates[i] <= left:
                    build(i, path + [candidates[i]], left - candidates[i])

        build(0, [], target)
        return out
```

exponential in target / smallest number.

</details>

<a id="partition-to-k-equal-sum-subsets"></a>

### 88. [Partition to K Equal Sum Subsets](https://leetcode.com/problems/partition-to-k-equal-sum-subsets/)

Medium · Product companies and startups

Split a list into k groups with the same sum.

Reported: [LinkedIn, machine learning engineer, posted December 2025](https://leetcode.com/discuss/post/7405614/linkedin-software-engineer-machine-learn-l9pd/).

<details><summary>Hint</summary>

Place the largest numbers first and try each group. Skip a group whose sum was already tried.

</details>

<details><summary>Answer</summary>

```python
class Solution:
    def canPartitionKSubsets(self, nums, k):
        goal, extra = divmod(sum(nums), k)
        if extra or max(nums) > goal:
            return False
        nums = sorted(nums, reverse=True)
        groups = [0] * k

        def place(i):
            if i == len(nums):
                return True
            tried = set()
            for g in range(k):
                if groups[g] + nums[i] <= goal and groups[g] not in tried:
                    tried.add(groups[g])
                    groups[g] += nums[i]
                    if place(i + 1):
                        return True
                    groups[g] -= nums[i]
            return False

        return place(0)
```

exponential, fast in practice after sorting.

</details>

## Matrix, maths and random sampling

Data science interviews ask random sampling more often than normal software interviews do. Practise all of these.

Learn it first in [Book 5, Part 13](../../interviews/Book5_DSA/Book5_DSA_Part13.md).

<a id="single-number"></a>

### 89. [Single Number](https://leetcode.com/problems/single-number/)

Easy · All companies

Every number appears twice except one. Find it.

<details><summary>Hint</summary>

XOR of a number with itself is 0, so XOR of the whole list leaves the single one.

</details>

<details><summary>Answer</summary>

```python
class Solution:
    def singleNumber(self, nums):
        out = 0
        for x in nums:
            out ^= x
        return out
```

O(n) time, O(1) space.

</details>

<a id="rotate-image"></a>

### 90. [Rotate Image](https://leetcode.com/problems/rotate-image/)

Medium · **Must do** · Product companies and startups

Turn a square grid 90 degrees clockwise, in place.

Reported: [Microsoft, data scientist](https://prachub.com/companies/microsoft/positions/data-scientist/categories/coding-and-algorithms); [Adobe and Salesforce versions on DataLemur](https://datalemur.com/questions).

<details><summary>Hint</summary>

Flip it upside down, then swap rows with columns.

</details>

<details><summary>Answer</summary>

```python
class Solution:
    def rotate(self, matrix):
        matrix.reverse()
        for r in range(len(matrix)):
            for c in range(r):
                matrix[r][c], matrix[c][r] = matrix[c][r], matrix[r][c]
```

O(n^2) time, O(1) space.

</details>

<a id="random-pick-with-weight"></a>

### 91. [Random Pick with Weight](https://leetcode.com/problems/random-pick-with-weight/)

Medium · **Must do** · Product companies and startups

Pick a position at random, where bigger weights are picked more often.

Reported: [LinkedIn, data scientist](https://prachub.com/companies/linkedin/positions/data-scientist/categories/coding-and-algorithms); [Uber, data scientist](https://prachub.com/companies/uber/positions/data-scientist/categories/coding-and-algorithms) (asked without replacement).

<details><summary>Hint</summary>

Build running totals, draw a random point on that line, and find its section with binary search.

</details>

<details><summary>Answer</summary>

```python
import random
from bisect import bisect_right
from itertools import accumulate

class Solution:
    def __init__(self, w):
        self.edges = list(accumulate(w))

    def pickIndex(self):
        point = random.random() * self.edges[-1]
        return bisect_right(self.edges, point)
```

O(n) to build, O(log n) per pick.

</details>

<a id="linked-list-random-node"></a>

### 92. [Linked List Random Node](https://leetcode.com/problems/linked-list-random-node/)

Medium · **Must do** · Product companies and startups

Return a random node when you do not know the length.

Reported: [LinkedIn, data scientist](https://prachub.com/companies/linkedin/positions/data-scientist/categories/coding-and-algorithms) (asked as sampling from an endless stream); [Amazon, data scientist](https://prachub.com/companies/amazon/positions/data-scientist/categories/coding-and-algorithms) (asked as reservoir sampling).

<details><summary>Hint</summary>

Reservoir sampling: replace the current pick with the ith item with chance 1/i.

</details>

<details><summary>Answer</summary>

```python
import random

class Solution:
    def __init__(self, head):
        self.head = head

    def getRandom(self):
        node, picked, i = self.head, None, 0
        while node:
            i += 1
            if random.randrange(i) == 0:
                picked = node.val
            node = node.next
        return picked
```

O(n) time, O(1) space.

</details>

<a id="generate-random-point-in-a-circle"></a>

### 93. [Generate Random Point in a Circle](https://leetcode.com/problems/generate-random-point-in-a-circle/)

Medium · **Must do** · Product companies and startups

Draw points evenly spread over a circle.

Reported: [Waymo, data scientist, listed September 2026](https://prachub.com/interview-questions/sample-points-uniformly-from-a-unit-disk); [Meesho, data scientist 1, Bengaluru, April 2025](https://leetcode.com/discuss/interview-experience/6746173/).

<details><summary>Hint</summary>

Draw a point in the surrounding square and try again if it falls outside the circle.

</details>

<details><summary>Answer</summary>

```python
import random

class Solution:
    def __init__(self, radius, x_center, y_center):
        self.r, self.x, self.y = radius, x_center, y_center

    def randPoint(self):
        while True:
            dx, dy = random.uniform(-1, 1), random.uniform(-1, 1)
            if dx * dx + dy * dy <= 1:
                return [self.x + dx * self.r, self.y + dy * self.r]
```

O(1) average time.

</details>

<a id="count-primes"></a>

### 94. [Count Primes](https://leetcode.com/problems/count-primes/)

Medium · Product companies and startups

Count the primes below n.

Reported: [Amazon, data scientist](https://prachub.com/companies/amazon/positions/data-scientist/categories/coding-and-algorithms).

<details><summary>Hint</summary>

Sieve: start with all numbers and cross out the multiples of each prime.

</details>

<details><summary>Answer</summary>

```python
class Solution:
    def countPrimes(self, n):
        if n < 3:
            return 0
        prime = [True] * n
        prime[0] = prime[1] = False
        i = 2
        while i * i < n:
            if prime[i]:
                for multiple in range(i * i, n, i):
                    prime[multiple] = False
            i += 1
        return sum(prime)
```

O(n log log n) time, O(n) space.

</details>

<a id="spiral-matrix"></a>

### 95. [Spiral Matrix](https://leetcode.com/problems/spiral-matrix/)

Medium · Product companies and startups

Read a grid in a spiral from the outside in.

Reported: [Walmart question on DataLemur](https://datalemur.com/questions).

<details><summary>Hint</summary>

Take the top row, then turn the rest of the grid and repeat.

</details>

<details><summary>Answer</summary>

```python
class Solution:
    def spiralOrder(self, matrix):
        out = []
        while matrix:
            out += matrix[0]
            matrix = [list(row) for row in zip(*matrix[1:])][::-1]
        return out
```

O(cells) time.

</details>

<a id="set-matrix-zeroes"></a>

### 96. [Set Matrix Zeroes](https://leetcode.com/problems/set-matrix-zeroes/)

Medium · Product companies and startups

If a cell is 0, set its whole row and column to 0.

<details><summary>Hint</summary>

First collect the rows and columns that hold a zero, then change the grid.

</details>

<details><summary>Answer</summary>

```python
class Solution:
    def setZeroes(self, matrix):
        rows = {r for r, row in enumerate(matrix) if 0 in row}
        cols = {c for c, col in enumerate(zip(*matrix)) if 0 in col}
        for r in range(len(matrix)):
            for c in range(len(matrix[0])):
                if r in rows or c in cols:
                    matrix[r][c] = 0
```

O(cells) time, O(rows + columns) space.

</details>
