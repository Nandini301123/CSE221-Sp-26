# def f(x):
#     return -x*x + 4 * x + 1

# def ternary_search(left, right, iteration = 100):
#     for _ in range(iteration):
#         m1 = left + (right - left) / 3
#         m2 = right - (right - left) / 3
        
#         if f(m1) < f(m2):
#             left = m1 
#         else:
#             right = m2 
#     return (left + right) / 2

# ans = ternary_search(0, 4)
# print("Maximum at x =", ans)
# print("Maximum value =", f(ans))



# def f(x):
#     return -x*x + 4*x + 1

# def ternary_search(left, right, iteration = 100):
#     for _ in range(iteration):
#         m1 = left + (right - left) / 3
#         m2 = right - (right - left) / 3
        
#         if f(m1) < f(m2):
#             left = m1
#         else:
#             right = m2 
#     return (left + right) / 2

# ans = ternary_search(0, 4)
# print('Maximum value at x =', ans)
# print('Maximum value = ', f(ans))





#Binary Search


# def binary_search(arr, target):
#     low = 0 
#     high = len(arr) - 1
    
#     while low <= high:
#         mid = (low + high) // 2
#         if arr[mid] == target:
#             return mid 
#         elif arr[mid] < target:
#             low = mid + 1
#         else:
#             high = mid - 1
    
#     return -1 

# arr = [1, 5, 8, 10]
# target = 8
# print(binary_search(arr, target))



#lower bound

# def lower_bound(arr, target):
#     low = 0 
#     high = len(arr)
    
#     while low <= high:
#         mid = (low + high) // 2
        
#         if arr[mid] < target:
#             low = mid + 1
#         else:
#             high = mid 
    
#     return low





# def upper_bound(arr, target):
#     low = 0
#     high = len(arr)
    
#     while low <= high:
#         mid = (low + high) // 2
        
#         if arr[mid] <= target:
#             low = mid + 1
#         else:
#             high = mid 
#     return low 


#linear search

def f(x):
    return -x**2 + 4*x + 1

def ternary_search(left, right, iteration = 100):
    for _ in range(iteration):
        m1 = left + (right - left) / 3
        m2 = high - (right - left) / 3
        
        if f(m1) > f(m2):
            