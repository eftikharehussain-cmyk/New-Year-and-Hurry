# New-Year-and-Hurry
n, k = map(int, input().split())
total_time = 240 - k
count = 0
time = 0
for i in range(1, n +1):
    time += i * 5
    if time <= total_time:
        count += 1
    else:
        break
print(count)
