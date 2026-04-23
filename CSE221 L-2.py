#1

# import sys
# input = sys.stdin.readline

# N, S = map(int, input().split())
# arr = list(map(int,input().split()))

# l = 0
# r = N - 1

# while l < r:
#     t = arr[l] + arr[r]
    
#     if t == S:
#         print(l + 1, r + 1)
#         break
#     elif t < S:
#         l += 1
#     else:
#         r -= 1
# else:
#     print(-1)



#2

# import sys
# input = sys.stdin.readline

# N, M, K = map(int, input().split())
# A = list(map(int, input().split()))
# B = list(map(int, input().split()))

# i = 0 
# j = M - 1

# diff = float('inf')
# i_1 = 1 
# j_1 = 1

# while i < N and j >= 0:
#     sum = A[i] + B[j]
#     diff_1 = abs(sum - K)
    
#     if diff_1 < diff:
#         diff = diff_1
#         i_1 = i + 1
#         j_1 = j + 1
        
#     if sum < K:
#         i += 1
#     else:
#         j -= 1

# print(i_1, j_1)




#3

# import sys
# input = sys.stdin.readline

# n, x = map(int, input().split())
# arr = list(map(int, input().split()))

# a = []
# for i in range(n):
#     a.append((arr[i], i + 1))
# a.sort()

# f = False
# for i in range(n - 2):
#     l = i + 1
#     r = n - 1
    
#     while l < r:
#         s = a[i][0] + a[l][0] + a[r][0]
#         if s == x:
#             print(a[i][1], a[l][1], a[r][1])
#             f = True
#             break
#         elif s < x:
#             l += 1
#         else:
#             r -= 1
    
#     if f:
#         break

# if not f:
#     print(-1)
    
    
    
    
#4

# import sys
# input = sys.stdin.readline

# N = int(input())
# A = list(map(int, input().split()))
# M = int(input())
# B = list(map(int, input().split()))

# i = 0
# j = 0
# r = []

# while i < N and j < M:
#     if A[i] <= B[j]:
#         r.append(A[i])
#         i += 1
#     else:
#         r.append(B[j])
#         j += 1

# while i < N:
#     r.append(A[i])
#     i += 1

# while j < M:
#     r.append(B[j])
#     j += 1

# print(*r)




#5

# import sys
# input = sys.stdin.readline

# N, K = map(int, input().split())
# arr = list(map(int, input().split()))
# l = 0
# sum = 0
# m_len = 0

# for i in range(N):
#     sum += arr[i]
    
#     while sum > K and l <= i:
#         sum -= arr[l]
#         l += 1
    
#     length = i - l + 1
#     if length > m_len:
#         m_len = length
        
# print(m_len)
    


#6 

# import sys
# input = sys.stdin.readline

# N, K = map(int, input().split())
# arr = list(map(int, input().split()))
# freq = {}
# l = 0
# d = 0
# m_len = 0


# for i in range(N):
#     if arr[i] not in freq:
#         freq[arr[i]] = 0
#         d += 1
    
#     freq[arr[i]] += 1
    
#     while d > K:
#         freq[arr[l]] -= 1
#         if freq[arr[l]] == 0:
#             del freq[arr[l]]
#             d -= 1
#         l += 1
        
    
#     length = i - l + 1
#     if length > m_len:
#         m_len = length
        
# print(m_len)


#7

# import sys 
# input = sys.stdin.readline

# def lower(arr, x):
#     l, r = 0, len(arr)
#     while l < r:
#         m = (l + r) // 2
#         if arr[m] < x:
#             l = m + 1
#         else:
#             r = m
#     return l

# def upper(arr, x):
#     l, r = 0, len(arr)
#     while l < r:
#         m = (l + r) // 2
#         if arr[m] <= x:
#             l =  m + 1
#         else:
#             r = m
#     return l

# n, q = map(int, input().split())
# a = list(map(int, input().split()))

# for i in range(q):
#     x, y = map(int, input().split())
#     l = lower(a, x)
#     r = upper(a, y)
#     print(r - l)



#8

import sys
input = sys.stdin.readline

T = int(input())

for i in range(T):
    k, x = map(int, input().split())
    b = k // (x - 1)
    r = k % (x - 1)

    if r == 0:
        a = b * x - 1
    else:
        a = b * x + r
    
    print(a)