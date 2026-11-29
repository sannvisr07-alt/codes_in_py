import time

n = int(input("Enter a positive number: "))

start = time.perf_counter()

reverse = 0
while n > 0:
    digit = n % 10
    reverse = reverse * 10 + digit
    n = n // 10

end = time.perf_counter()

print("Reversed number:", reverse)
print("Time taken:", format(end - start, ".8f"), "seconds")
