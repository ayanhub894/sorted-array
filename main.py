def is_sorted(arr): 
    length = len(arr) 
    if length == 0 or length == 1: 
        return True 
    return arr[0] <= arr[1] and is_sorted(arr[1:]) 
array_length = int(input("Enter the length of the array: ")) 
array = [] 
for i in range(array_length): 
    element = int(input(f"Enter element {i + 1}: ")) 
    array.append(element) 



if is_sorted(array): 
    print("The array is sorted.") 
else: 
    print("The array is not sorted.")