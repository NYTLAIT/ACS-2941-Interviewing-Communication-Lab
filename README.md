# Purpose #
Practice for interviews by answering leetcode questions by restating, asking clarifications, stating assumptions, and thinking out loud before actually coding.

Comes after 2941-Communication-Lab repo.

## Problem 1 ##
https://leetcode.com/problems/remove-duplicates-from-sorted-array/description/

Question Given:
Given an integer array nums sorted in non-decreasing order, remove the duplicates in-place such that each unique element appears only once. The relative order of the elements should be kept the same.

Consider the number of unique elements in nums to be k​​​​​​​​​​​​​​. After removing duplicates, return the number of unique elements k.

The first k elements of nums should contain the unique numbers in sorted order. The remaining elements beyond index k - 1 can be ignored.

Restatement:
So Ill have an integer array named nums that goes in non-decreasing order. I am to remove duplicates in-place, or without creating a seperate copy and the order should be kept.

The number of the unique items will be stored in a variable k which is to be returned after all duplicates are removed.

Clarification:
- The last part of the question is just a clarification of how the problem will be evaluated and reinforce the idea that I am to return k and modify the array nums?
- How long is the array?
- What language can I work this problem on?
- Will this ever need to account for non-integer arrays or other safeguards?
- What happens if the array is empty?

Assumptions:
- I must modify the array but I can have extra space
- I will assume the number of duplicates is infinite

Thinking Out Loud:
Since I must modify the array, I must pop out the duplicates regardless of how I am to find the duplicates. I could use count() or indexof() to find the duplicates but that would make it O(n^2). The solution I can think of is:
-create variable k
-create variables index, current number, and appearance count
then back track from there but that would take more time than:
-store current number and compare to the next element
-if the same, pop out the next element (meaning must have for loop and store index (i))
-when next number no longer is the same, change current number and repeat steps above
That would be the most efficient way of doing it without any hubris and will remain O(n).

Remaining time to code: 12mins
Finished: code - true (1min left)

Suggested Improvements:
- I would test it and put in safeguards
- I would try to see if it can be more concise

## Problem 2 ##

