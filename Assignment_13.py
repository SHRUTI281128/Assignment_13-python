import threading
import time

def print_numbers():
    for i in range(1, 6):
        print("Number:", i)
        time.sleep(1)

def print_letters():
    for letter in ['A', 'B', 'C', 'D', 'E']:
        print("Letter:", letter)
        time.sleep(1)

def print_squares():
    for i in range(1, 6):
        print("Square of", i, "=", i * i)
        time.sleep(1)

# Create threads
t1 = threading.Thread(target=print_numbers)
t2 = threading.Thread(target=print_letters)
t3 = threading.Thread(target=print_squares)

# Start threads
t1.start()
t2.start()
t3.start()

# Wait for all threads to finish
t1.join()
t2.join()
t3.join()

print("All tasks completed successfully.")



'''OUTPUT
Number: 1Square of 
Letter: 1 = 1A

Square of 2 Number:Letter: B
 2=
 4
Number: 3
Letter: C
Square of 3 = 9
Number: 4
Letter: D
Square of 4 = 16
Number: 5
Letter: E
Square of 5 = 25
All tasks completed successfully.'''