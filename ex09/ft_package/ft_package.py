def count_in_list(lst: list, dst: str):
    return sum(1 for item in lst if item == dst)
