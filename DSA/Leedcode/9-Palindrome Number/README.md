Intuition
A palindrome number reads the same forward and backward.
Reverse the given number and compare it with the original number.
If both are equal, return True; otherwise, return False.
Negative numbers are not palindromes.

Approach
Check whether the number is negative.
Store the original number.
Extract the last digit using % 10.
Build the reversed number.
Remove the last digit using // 10.
Compare the original and reversed numbers

Complexity
Time complexity:O(logn)

Space complexity:O(1)
