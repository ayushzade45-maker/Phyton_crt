a=[1,2,3,4,5]
k=2

a=a[-k:]+a[:-k]
print(a)

arr = list(map(int, input().split()))
k = int(input())

k = k % len(arr)
arr = arr[-k:] + arr[:-k]

print(arr)