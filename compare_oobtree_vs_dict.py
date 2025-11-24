import csv
import timeit
from BTrees.OOBTree import OOBTree
from colorama import Fore, Style, init

init(autoreset=True)


# Function for loading data from a CSV file
def load_items_data(filename):
    items = []
    with open(filename, "r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        for row in reader:
            item = {
                "ID": int(row["ID"]),
                "Name": row["Name"],
                "Category": row["Category"],
                "Price": float(row["Price"]),
            }
            items.append(item)
    return items


# Function for adding an item to an OOBTree
def add_item_to_tree(tree, item):
    tree.insert(item["ID"], item)


# Function for adding an item to a dict
def add_item_to_dict(items_dict, item):
    items_dict[item["ID"]] = item


# Function for a range query on an OOBTree
def range_query_tree(tree, min_price, max_price):
    result = []
    for key, value in tree.items(min_price, max_price):
        if min_price <= value["Price"] <= max_price:
            result.append(value)
    return result


# Function for a range query on a dict
def range_query_dict(items_dict, min_price, max_price):
    result = []
    for item in items_dict.values():
        if min_price <= item["Price"] <= max_price:
            result.append(item)
    return result


# Main function for comparing data structures
def compare_structures(filename):
    # Loading data
    items = load_items_data(filename)

    # Creating OOBTree and dict
    tree = OOBTree()
    items_dict = {}

    # Adding elements to OOBTree and dict
    for item in items:
        add_item_to_tree(tree, item)
        add_item_to_dict(items_dict, item)

    # Function to measure range query time for OOBTree
    def time_range_query_tree():
        # Example range: prices from 10 to 100
        return range_query_tree(tree, 10, 100)

    # Function to measure range query time for dict
    def time_range_query_dict():
        # Example range: prices from 10 to 100
        return range_query_dict(items_dict, 10, 100)

    # Measuring time for 100 range queries on OOBTree
    oobtree_time = timeit.timeit(time_range_query_tree, number=100)

    # Measuring time for 100 range queries on dict
    dict_time = timeit.timeit(time_range_query_dict, number=100)

    # Printing results
    print(Fore.GREEN + f"Total range_query time for OOBTree: {oobtree_time:.6f} seconds")
    print(Fore.RED + f"Total range_query time for Dict: {dict_time:.6f} seconds")
    if oobtree_time < dict_time:
        print(Fore.YELLOW + "OOBTree is faster than Dict for range queries!")
    else:
        print(Fore.YELLOW + "Dict is faster than OOBTree for range queries!")


if __name__ == "__main__":
    # Path to the data file
    filename = "generated_items_data.csv"

    # Compare structures
    compare_structures(filename)
