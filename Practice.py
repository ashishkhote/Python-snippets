# # PALINDROME CHECK
# # a = int(input())
# # temp = a
# # rev = 0
# # while temp > 0:
# #     digit = temp % 10
# #     rev = rev * 10 + digit
# #     temp = temp // 10
# # if a == rev :
# #     print("Palindrome")
# # else :
# #     print("Non Palindrome")

# # COUNT THE NUMBER OF DIGIT
# # a = int(input())
# # temp = a
# # count = 0
# # while temp > 0 :
# #     temp = temp // 10
# #     count += 1
# # print(count)

# # SUM OF THE ARRAY
# # a = list(map(int,input().split(",")))
# # total = 0
# # for i in a :
# #     total += i
# # print(total)

# # FIND THE LARGEST NUMBER FROM ARRAY
# # a = list(map(int,input().split(",")))
# # largest = a[0]
# # smallest = a[0]
# # for i in a :
# #     if i > largest:
# #         largest = i
# #     if i < smallest:
# #         smallest = i
# # print(largest, smallest)

# # MERGED ONE ARRAY TO ANOTHER
# # a = list(map(int,input("Enter first array : ").split()))
# # b = list(map(int,input("Enter second array : ").split()))
# # n1 = len(a)
# # n2 = len(b)
# # c = [0]*(n1+n2)
# # for i in range(n1):
# #     c[i] = a[i]
# # for j in range(n2):
# #     c[n1+j] = b [j]
# # print(c)

# # COPY ONE ARRAY TO ANOTHER
# # a = list(map(int,input().split(",")))
# # b = [0]*(len(a))

# # for i in range(len(a)):
# #     b[i] = a[i]
# # print(b)

# # COUNT EVEN AND ODD NUMBER
# # a = list(map(int,input().split(",")))
# # even = 0
# # odd = 0

# # for i in a :
# #     if i % 2 == 0:
# #         even += 1
# #     else:
# #         odd += 1
# # print(even,odd)

# # COUNT THE FREQUENCIES OF CHARACTER FROM ARRAY :
# # a = list(map(int,input().split(",")))
# # n = len(a)

# # for i in range(n):
# #     seen = False
# #     count = 1

# #     for j in range(i):
# #         if a[i] == a[j]:
# #             seen = True

# #     if seen:
# #         continue

# #     for k in range(i+1,n):
# #         if a[i] == a[k]:
# #             count += 1

# #     print(a[i],"-->",count)

# # Duplicate of array
# # a = list(map(int,input().split(",")))
# # n = len(a)

# # for j in range(n):
# #     duplicate = False
# #     for k in range(j):
# #         if a[j] == a[k]:
# #             duplicate = True

# #     if duplicate:
# #         continue

# #     for l in range(j+1,n):
# #         if a[j] == a[l]:
# #             print(a[j], end=" ")
# #             break

# # REMOVE DUPLICATES FROM ARRAY

# # a = list(map(int,input().split(",")))
# # n = len(a)
# # for i in range(n):
# #     duplicate = False
# #     for j in range(i):
# #         if a[i] == a[j]:
# #             duplicate = True

# #     if not duplicate:
# #         print(a[i], end=" ")

# # AVERAGE OF ARRAY

# # a = list(map(int,input().split()))
# # n = len(a)
# # summ = 0
# # for i in range(n) :
# #     summ += a[i]

# # avg = summ / n
# # print(avg)

# # MISSING NUMBER
# # a = list(map(int,input().split()))
# # n = len(a)+1

# # summ = 0
# # total = n * (n+1) //2

# # for i in a:
# #     summ += i

# # missing = total - summ
# # print(missing)

# # REVERSE AN ARRAY
# # a = list(map(int, input().split()))
# # n = len(a)

# # left = 0
# # right = n -1

# # while left < right :
# #     a[right],a[left] = a[left],a[right]
# #     left += 1
# #     right -= 1
# # print(a)

# # ROTATE ARRAY TO THE LEFT

# # a = list(map(int,input().split()))
# # n = len(a)
# # k = 2

# # for _ in range(k):
# #     last = a[n-1]
# #     for i in range(n-1,0,-1):
# #         a[i] = a[i-1]
# #     a[0] = last
# # print(a)

# # SHIFT ZEROS TO THE LAST

# # a = list(map(int,input().split()))
# # n = len(a)
# # j = 0
# # for i in range(n):
# #     if a[i] == 0:
# #         a[i],a[j] = a[j],a[i]
# #         j += 1
# # print(a)


# # SORT ARRAY IN THE ASCENDING ORDER
# # a = list(map(int,input().split()))
# # n = len(a)

# # for i in range(n):
# #     for j in range(i+1):
# #         if a[i]<a[j]:
# #             temp = a[i]
# #             a[i] = a[j]
# #             a[j] = temp
# # print(a)

# # def Primecheck():
# #     n = int(input("Enter an valid value : "))
# #     for i in range (2, n):
# #         if n % i == 0:
# #             print("Is Non-Prime")
# #             break
# #     else :
# #         print("Prime")
# # Primecheck()


# # CHECK PRIME NUMBER OR NOT

# # n = int(input())

# # for i in range(2,n):
# #     if n % i == 0:
# #         print("Non Prime")
# #         break
# # else:
# #     print("Prime")

# # temp = int(input())
# # n = temp
# # nod = len(str(n))
# # arm = 0

# # while n > 0 :
# #     digit = n % 10
# #     arm = arm + digit ** (nod)
# #     n = n //10

# # if temp == arm:
# #     print("Armstrong")
# # else:
# #     print("Non Armstrong")


# a = list(map(int,input().split()))
# maxx = a[0]
# small = a[0]

# for i in range(len(a)):
#     if a[i] > maxx:
#         maxx = a[i]
#     if a[i] < small :
#         small = a[i]

# second_largest = small

# for i in range(len(a)):
#     if a[i] < maxx and a[i] > second_largest:
#         second_largest =a[i]

# second_smallest = maxx
# for i in range(len(a)):
#     if a[i] > small and a[i] < second_smallest:
#         second_smallest = a[i]

# print(second_largest, second_smallest)

# N = int(input())
# arr = [int(input()) for n in range(N)]
# print(arr)
# N = int(input())
# arr=[int(input()) for n in range(N)]
# even_count = 0
# odd_count = 0
# for i in arr:
#     if i % 2 == 0:
#         even_count+= 1
#     else :
#         odd_count += 1
# print(even_count,odd_count)


# a = [1,2,3,4,5,5,4,3,2,1]
# freq = {}

# for i in range(len(a)):
#     freq[a[i]]=freq.get(a[i],0)+1
# print(min)


# a = int(input("Enter an value : "))
# b = int(input("Enter another value : "))

# total = a + b
# print(f"The sum is {total}")

# a = int(input("Enter number to check : "))
# original = a
# reverse = 0

# while a > 0 :
#     digit = a % 10
#     reverse = reverse * 10 + digit
#     a = a // 10

# if reverse == original:
#     print("Palindrome")
# else :
#     print("Non Palindrome")


# n = int(input("Enter number to check : "))
# count = 0

# while n > 0:
#     n = n // 10
#     count += 1
# print(count)

# a = 12345
# o = a
# count = 0
# while o > 0:
#     count += 1
#     o = o // 10
# print(f"The Total Count is {count}")

# a = 121
# o = a
# rev = 0

# while o > 0 :
#     digit = o % 10
#     rev = rev * 10 + digit
#     o = o // 10
# if rev == a :
#     print(f"The Number Is Palindrome")
# else:
#     print(f"The Number Is Not Palindrome")

# a = [10,20,30,40,50,60]
# largest = a[0]
# smallest = a[0]

# for i in range(len(a)):
#     if a[i] > largest :
#         largest = a[i]

# for i in range(len(a)):
#     if a[i] < smallest :
#         smallest = a[i]

# second_smallest = largest
# for i in range(len(a)):
#     if a[i] > smallest and a[i] < second_smallest:
#         second_smallest = a[i]

# second_largest = smallest
# for i in range(len(a)):
#     if a[i] < largest and a[i] > second_largest :
#         second_largest = a[i]

# third_smallest = largest
# for i in range(len(a)):
#     if a[i] > second_smallest and a[i] < third_smallest:
#         third_smallest = a[i]

# third_largest = smallest
# for i in range(len(a)):
#     if a[i] < second_largest and a[i] > third_largest :
#         third_largest = a[i]

# print(f"The third smallest is {third_smallest} and third largest is {third_largest}")

# a = [1,2,3,4,5,6,7,8,9,10]
# b = [0]*len(a)
# for i in a:
#     if i % 2 == 0 :

# def func(x,n):
#     if n == 0 :
#         return
#     print(x)
#     func(x,n-1)
# func(15,5)

# def func(count ,n):
#     if count > n :
#         return
#     print(count)
#     func(count+1,n)
# func(1,10)

# def func(n):
#     if n == 0:
#         return
#     func(n-1)
#     print(n)
# func(5)


# def palindrome():
#     n = int(input("Enter an number : "))
#     original = n
#     rev = 0
#     last_digit = 0

#     while(n > 0):
#         last_digit = n % 10
#         rev = rev*10 + last_digit
#         n = n // 10

#     if original == rev :
#         print("Palindrome")
#     else :
#         print("Non Palindrome")

# palindrome()

# def prime():

#     n = int(input("Enter an value to check :"))

#     if n <= 1:
#         print("Non Prime")
#         return

#     for i in range(2,n):
#         if n % i == 0 :
#             print("Non Prime")
#             break

#     else:
#         print("Prime")

# prime()


def letter():

    for i in range(1, 7):
        for j in range(1, 7):
            if (
                (i == 1 and j == 1)
                or (i == 2 and j == 1)
                or (i == 4 and j == 1)
                or (i == 5 and j == 1)
                or (i == 2 and j == 3)
                or (i == 1 and j == 2)
                or (i == 1 and j == 3)
                or (i == 3 and j == 1)
                or (i == 3 and j == 2)
                or (i == 3 and j == 3)
                or (i == 4 and j == 3)
                or (i == 5 and j == 3)
            ):
                print("*", end=" ")
            else:
                print(" ", end=" ")
        print()


letter()