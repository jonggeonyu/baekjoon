h, m = map(int, input().split())
c = int(input())

total = h * 60 + m + c
end_h = (total // 60) % 24
end_m = total % 60

print(end_h, end_m)