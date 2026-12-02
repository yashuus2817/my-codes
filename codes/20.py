# Menu-driven program to perform operations on a Python list
def display(l):
    print("Current list:", l)

def length(l):
    print("The length of the list is:", len(l))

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

def append(l):
    ele = int(input("Enter element to append: "))
    l.append(ele)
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
    l.sort()
    display(l)

def reverse(l):
    l.reverse()
    display(l)

def count(l):
    v = int(input("Enter value to count: "))
    print("Number of times the value is present:", l.count(v))

def find(l):
    if not l:
        print("List is empty!")
        return
    print("The minimum value is:", min(l))
    print("The maximum value is:", max(l))

def add(l):
    print("The sum of elements is:", sum(l))

n = int(input("Enter number of values for the list: "))
my_list = []
for i in range(n):
    my_list.append(int(input(f"Enter value {i + 1}: ")))

while True:
    print("\n---MENU---")
    print("1. Display")
    print("2. Length")
    print("3. Access & Search")
    print("4. Replace")
    print("5. Insert")
    print("6. Append")
    print("7. Delete")
    print("8. Sort")
    print("9. Reverse")
    print("10. Count")
    print("11. Find (Min/Max)")
    print("12. Sum")
    print("13. Exit")
    choice = int(input("Enter your choice: "))

    if choice == 1:
        display(my_list)
    elif choice == 2:
        length(my_list)
    elif choice == 3:
        access(my_list)
    elif choice == 4:
        replace(my_list)
    elif choice == 5:
        insert(my_list)
    elif choice == 6:
        append(my_list)
    elif choice == 7:
        delete(my_list)
    elif choice == 8:
        sort(my_list)
    elif choice == 9:
        reverse(my_list)
    elif choice == 10:
        count(my_list)
    elif choice == 11:
        find(my_list)
    elif choice == 12:
        add(my_list)
    elif choice == 13:
        print("Exiting...")
        break
    else:
        print("Invalid choice!")
