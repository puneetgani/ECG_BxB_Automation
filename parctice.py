# def is_palindrome(s):
#     for i in range(len(s)):
#         a = s[i]
#         b = s[(len(s) - i)-1]
#         if a != b:
#             return False
#         else:
#             i += 1
#     return True

# s = "punep"

# print(is_palindrome(s))


# solution 

# def is_palindrome(s):
#     left = 0
#     right = len(s) - 1
#     while left < right:
#         if s[left] != s[right]:
#             return False
#         left += 1
#         right -= 1
#     return True

# s = "punup"

# print(is_palindrome(s))

def find_sum_of_three(nums, target):
   left = 0
   right = len(nums) - 1
   i = left + 1
   while left < right:
      if nums[left] + nums[i] + nums[right] == target:
         return True
      left += 1
      i += 1
      right -= 1
   return False


n = [1,2,7,3]

print(find_sum_of_three(n,6))

