"""
simple program to compute statistics from user input numbers
"""

user_input = input("Enter numbers separated by commas: ")

try:
    numbers =[int(x.strip()) for x in user_input.split(",") if x.strip()]

    if not numbers:
        print("No numbers provided")
    else:
        count = len(numbers)
        print(f"Count: {count}")
        print(f"Sum: {sum(numbers)}")

        average = sum(numbers) /count
        print(f"Average: {average}")

        print(f"Max: {max(numbers)}")
        print(f"Min: {min(numbers)}")

        # calculate median
        sort_nums = sorted(numbers)
        middle_index = count // 2

        if count % 2 == 1:
            median = middle_index
        else:
            left_index = middle_index - 1
            median = (sort_nums[middle_index] + sort_nums[left_index]) / 2

        print(f"Median: {median}")

except ValueError:
    print("Invaild input. Please enter only numbers.")
