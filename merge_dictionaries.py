dict1 = {'a': 10, 'b': 20}
dict2 = {'b': 30, 'c': 40}


def merge():
    return {**dict1, **dict2}


merged_dict = merge()
print("Merged Dictionary:", merged_dict)
