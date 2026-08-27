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
Finished: 1min left

Suggested Improvements:
- I would test it and put in safeguards
- I would try to see if it can be more concise

AFTER CHECKING:
- The code is fundamentally wrong. The pseusocode and the actually coding may have a huge mismatch gap in translating.

## Problem 2 ##
https://leetcode.com/problems/power-of-three/description/

Given question:
Given an integer n, return true if it is a power of three. Otherwise, return false. 
An integer n is a power of three, if there exists an integer x such that n == 3^x.

Restate:
I will be givne an integer and I am to determine if it is a power of 3, and if it is, I return true and false if not.

Questions:
- Are there any constraints?
- Is there a range for integers given?
- Will it only be integers thancan be given or must I put safeguards?
- What language can I use?
- Is there a specific way youd like for me to do this or methods and attributes that I may not use?
- May I use the internet?

Follow up: 
Could you solve it without loops/recursion?

Assumptions:
- I assume I can use any language and method
- I assume log and cube if there are, is O(1)

Thinking Out Loud:
- My first thought is to possibly use either python or javascript pair with their log properties. That would then just make the system give out a nummber of how many times 3 can be multiplied into it. Then use type to check if the output of log is a float or an integer, if it is an integer then it should be a power of three.
- I would check if theres a simpler version of the log, and see if I can just simply cube it as that should be more intuitive for humans to conceptually understand.
- I could also divide by 3 until I hit exactly 3 or under, then it wont be a power of three.
- Since the given number is an integer, I can just rule out negatives right away as  and will not have to worry about negative powers since integers are whole numbers.

- I would check cube first as thats most intuitive and if not then log as those will be the quickest and concise code, and should be O(1).
- Process: 1. cube or log integer 2. check if output is an integer/float 3. Return true or false 4. Check with 27 and 8

Remaining time to code: 15mins
Finished time: 5mins left after checking it works

Suggested Improvements:
I dont think I would have dont it any differently. I think its the most concise it can be and use the less amount of resource as possible. I learned mid way that cubing does not work like that so the only thing that can be done would have been to use log.

AFTER CHECKING:
- math.log uses floating-point arithmetic, and for larger powers of three it doesn't come out to a clean integer. For example: math.log(3**15, 3) = 14.999999999999998
- no handling for negatives which would give ValueError
- given best integer-only arithmetic answer:
def is_power_of_three(n):
    if n <= 0:
        return False
    while n % 3 == 0:
        n //= 3
    return n == 1
neat alternative is:
def is_power_of_three(n):
    return n > 0 and 1162261467 % n == 0
