import re


# create a txt file named "expenses.txt" for this to work

# This function determines if a prodict is a drink food or toy
def categorize(item):
    # lowers all letters so upper or lower doesn't matter
    category = input('(D)rink, (F)ood, (T)oy: ').lower()
    if category == 'd':
        return str(item) + ' drink'
    elif category == 'f':
        return str(item) + ' food'
    elif category == 't':
        return str(item) + ' toy'


# this function allows the user to view any item inside the list
def view_item(number):
    with open("expenses.txt", "r") as file:
        total_items = file.readlines()
        # this ensures that the user can't open an item out of the lists range
        if int(number) > int(len(total_items)):
            print("There are not that many items in your list")
        else:
            print(f"Grocery list item {number}: {total_items[int(number) - 1]}")


# this function allows the user to add an item to the list
def add_item(item):
    # this calls the previous function to categorize the item
    product = categorize(item)
    cost = input("How much does this cost: $")
    with open("expenses.txt", "a") as file:
        file.write(str(product) + ' ' + str(cost) + '\n')


# this function prints the total cost of the items based on their categories
def summary(category):
    care = []

    # convert single-letter input to full word
    if category == 'f':
        category = 'food'
    elif category == 'd':
        category = 'drink'
    elif category == 't':
        category = 'toy'

    with open("expenses.txt", "r") as file:
        total_items = file.readlines()

    for item in total_items:
        if category == "a" or category in item:
            numbers = re.findall(r"\d+\.?\d*", item)

            if numbers:
                care.append(float(numbers[0]))

    print(sum(care))


# main function allows the user to manipulate the list in any way until they decide to quit
def main():
    while True:
        command = input("(A)dd item to list, (V)iew item, (C)heck how much stuff costs, (Q)uit: ").lower()
        if command == 'a':
            item = input("Pick an item to add: ")
            add_item(item)
        elif command == 'v':
            index = input("Pick an item to check out: ")
            view_item(index)
        elif command == 'c':
            category = input("(F)ood, (D)rink, (T)oy, (A)ll: ").lower()
            summary(category)
        elif command == 'q':
            break
        else:
            print("That is not an option pick again")

# calls main function
main()
