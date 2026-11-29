#Intuition
We need to check each number from 1 to n.
If a number is divisible by both 3 and 5, print FizzBuzz.
If divisible by 3, print Fizz.
If divisible by 5, print Buzz.
Otherwise, print the number.

#Approach
Create an empty result list.
Use a for loop from 1 to n.
Check divisibility using the modulus (%) operator.
Use if, elif and else conditions.
Add the corresponding output to the result list.
Return the result list.
#Complexity
Time complexity:O(n)
Because the loop runs n times.

Space complexity:O(n)
Because we store n elements in the result list
