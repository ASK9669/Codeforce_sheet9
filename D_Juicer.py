n, b, d = map(int, input().split())
sizes = map(int, input().split())

waste = 0
cleanings = 0

for size in sizes:
    if size <= b:
        waste += size
        if waste > d:
            cleanings += 1
            waste = 0

print(cleanings)