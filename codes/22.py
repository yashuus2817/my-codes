# Menu-driven program to perform operations on an array
import array as arr

def display(l):
    print("Current Array:", l)

def length(l):
    print("The length of the Array is:", len(l))

def search(l, x):
    for i in range(len(l)):
        if l[i] == x:
            return i
    print("Element not found.")
    return None

def access(l):
    i = int(input("Enter index to access: "))
    if i < 0 or i >= len(l):
        print("Index out of bounds!")
    else:
        print("The element at index", i, "is:", l[i])
    v = int(input("Enter value to search: "))
    x = search(l, v)
    if x is not None:
        print(f"Value found at index {x}: element is {l[x]}")

def replace(l):
    j = int(input("Enter index to replace: "))
    if j < 0 or j >= len(l):
        print("Index out of bounds!")
    else:
        new_val = int(input("Enter new value: "))
        l[j] = new_val
        display(l)
    old_val = int(input("Enter existing value to replace: "))
    y = search(l, old_val)
    if y is not None:
        new_val = int(input("Enter new value: "))
        l[y] = new_val
        display(l)

def insert(l):
    t = int(input("Enter index to insert at: "))
    val = int(input("Enter value to insert: "))
    if t < 0 or t > len(l):
        print("Wrong index!")
    else:
        l.insert(t, val)
        display(l)

def delete(l):
    i = int(input("Enter index to delete: "))
    if i < 0 or i >= len(l):
        print("Wrong index!")
    else:
        l.pop(i)
        display(l)
    val = int(input("Enter value to search and delete: "))
    x = search(l, val)
    if x is not None:
        l.pop(x)
        display(l)

def sort(l):
    display(sorted(l))

def count(l):
    v = int(input("Enter value to count: "))
    print("Number of times the value is present:", l.count(v))

def minmax(l):
    if not l:
        print("Array is empty!")
        return
    print("The minimum value is:", min(l))
    print("The maximum value is:", max(l))

def concat(l):
    n1 = int(input("Enter number of values for the new array: "))
    m = arr.array('i', [])
    print("Enter the array elements:")
    for i in range(n1):
        m.append(int(input()))
    c = l + m
    print("Array is:", c)

n = int(input("Enter number of values for the array: "))
a = arr.array('i', [])
print("Enter the array elements:")
for i in range(n):
    a.append(int(input()))

print("The Array is:", end=" ")
for i in range(n):
    print(a[i], end=" ")

while True:
    print("\n---MENU---")
    print("1. Display")
    print("2. Length")
    print("3. Access & Search")
    print("4. Replace")
    print("5. Insert")
    print("6. Delete")
    print("7. Sort")
    print("8. Count")
    print("9. MinMax")
    print("10. Concat")
    print("11. Exit")
    choice = int(input("Enter your choice: "))

    if choice == 1:
        display(a)
    elif choice == 2:
        length(a)
    elif choice == 3:
        access(a)
    elif choice == 4:
        replace(a)
    elif choice == 5:
        insert(a)
    elif choice == 6:
        delete(a)
    elif choice == 7:
        sort(a)
    elif choice == 8:
        count(a)
    elif choice == 9:
        minmax(a)
    elif choice == 10:
        concat(a)
    elif choice == 11:
        print("Exiting...")
        break
    else:
        print("Invalid choice!")
