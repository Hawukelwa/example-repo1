def quick_sort(items, low, high):
    if low < high:
        # Find the pivot's final position after rearranging. # Step 1: Split the list into two parts
        mid = partition(items, low, high)

        # Sort everything on the left of the pivot
        items = quick_sort(items, low, mid - 1)

        # Sort everything on the right of the pivot
        items = quick_sort(items, mid + 1, high)

    return items

def partition(items, low, high):
    pivot = items[low]  # Choose the first number as the pivot

    while low < high:
        # Look from the end to find a smaller number than the pivot. Move the high pointer to the left until a number less than the pivot is found
        while low < high and items[high] >= pivot:
            high -= 1
        if low < high:
            items[low] = items[high]  # move the smaller number to the front/left

        # Look from the start to find a bigger number than the pivot. Move the low pointer to the right until a number greater than the pivot is found
        while low < high and items[low] <= pivot:
            low += 1
        if low < high:
            items[high] = items[low]  # move the bigger number to the back/right

    # Put the pivot in the correct position
    items[low] = pivot
    return low  # Return the position of the pivot

example_list = [33, 10, 59, 26, 41, 58, 18]
sorted_list = quick_sort(example_list, 0, len(example_list) - 1)
print(sorted_list)