arr = [94, 92, 93, 95, 95, 97, 94, 7]

for i in range(len(arr) - 1):
    ok = True
    for j in range(len(arr) - 1 - i):
        if arr[j]>arr[j+1]:
            arr[j], arr[j+1] = arr[j+1], arr[j]
            ok = False

    if ok:
        break

print(arr)