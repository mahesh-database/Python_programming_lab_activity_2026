# Unit-4A Task-8: Merge two dictionaries with update() without changing the original

dict_data = {"a": 1, "b": 2}
dict_extra = {"b": 3, "c": 4}

dict_merged = dict_data.copy()      # copy, so dict_data is not changed
dict_merged.update(dict_extra)      # update
print("Merged:", dict_merged)
