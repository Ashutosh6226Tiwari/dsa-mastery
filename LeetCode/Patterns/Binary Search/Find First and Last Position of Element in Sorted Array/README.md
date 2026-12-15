# 📝 Find First and Last Position of Element in Sorted Array (LeetCode)

🔗 [Problem Link](https://leetcode.com/problems/find-first-and-last-position-of-element-in-sorted-array/?__cf_chl_rt_tk=Ct_30OogxgJAMsWujMsTqd0klhxNVEQ2ll2QFhgWZXYFrefc6646i7N17QfSPuk5zkJ4oD6NLJXCB1FnEpxZZfBwUTgveeko8SJ1QgwdUnFYIETmizUfZN9e9iY3lfaZJOM5VbMy4QLw7oFArPzJUREFiRwa24T_Lg)

![Difficulty](https://img.shields.io/badge/Difficulty-Medium-orange) ![Language](https://img.shields.io/badge/Language-Python-blue)

### 💡 Tags
Array, Binary Search

### 🚀 Performance
- **Runtime:** N/A
- **Memory:** N/A

---

### 📜 Problem Description

Given an array of integers  `nums`  sorted in non-decreasing order, find the starting and ending position of a given  `target`  value.

If  `target`  is not found in the array, return  `[-1, -1]` .

You must write an algorithm with  `O(log n)`  runtime complexity.

OriginalPython3 **Example 1:**

```
Input: nums = [5,7,7,8,8,10], target = 8
Output: [3,4]

```

**Example 2:**

```
Input: nums = [5,7,7,8,8,10], target = 6
Output: [-1,-1]

```

**Example 3:**

```
Input: nums = [], target = 0
Output: [-1,-1]

```

**Constraints:**

	
- `0 <= nums.length <= 105`
	
- `-109 <= nums[i] <= 109`
	
- `nums`  is a non-decreasing array.
	
- `-109 <= target <= 109`