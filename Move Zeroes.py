# Move Zeroes

## Problem Statement
Given a list of integers `nums`, move all `0`s to the **end** of the list while maintaining the **relative order** of all non-zero elements. Modify `nums` **in-place** without returning a new list.

### Examples
* **Input:** `[0, 1, 0, 3, 12]` -> **Output:** `[1, 3, 12, 0, 0]`
* **Input:** `[0]` -> **Output:** `[0]`
* **Input:** `[1, 0, 0, 2, 3, 0, 4, 0, 5]` -> **Output:** `[1, 2, 3, 4, 5, 0, 0, 0, 0]`

---

## Approach 1: In-Place `.pop()` + `.append()` (Initial Attempt)
Scans by index and pops zeros to append them at the end. Can skip consecutive zeros (`[1, 0, 0, 2]`) because removing an element shifts subsequent items left while `i` still increments.

```python
l = [1, 2, 3, 0, 4, 0, 5]
for i in range(len(l)):
    if l[i] == 0:
        a = l[i]
        l.pop(i)
        l.append(a)
print(l)
```

* **Time Complexity:** O(n^2) in the worst case due to index shifts on `pop(i)`
* **Space Complexity:** O(1) auxiliary space

---

## Approach 2: Two-Pass Non-Zero Placement (`pos`)
Writes every non-zero value to `nums[pos]` in a first pass, then fills index `pos` through the end of the list with `0`.

```python
def move_zeroes(nums: list[int]) -> None:
    pos = 0
    for num in nums:
        if num != 0:
            nums[pos] = num
            pos += 1

    for i in range(pos, len(nums)):
        nums[i] = 0


l = [1, 2, 3, 0, 4, 0, 5]
move_zeroes(l)
print(l)
```

* **Time Complexity:** O(n)
* **Space Complexity:** O(1) in-place

---

## Approach 3: Single-Pass Swap
Maintains `pos` at the next slot for a non-zero element and swaps `nums[pos]` with `nums[i]` whenever `nums[i] != 0`.

```python
def move_zeroes(nums: list[int]) -> None:
    pos = 0
    for i in range(len(nums)):
        if nums[i] != 0:
            nums[pos], nums[i] = nums[i], nums[pos]
            pos += 1


l = [1, 0, 0, 2, 3, 0, 4, 0, 5]
move_zeroes(l)
print(l)
```

* **Time Complexity:** O(n)
* **Space Complexity:** O(1) in-place
