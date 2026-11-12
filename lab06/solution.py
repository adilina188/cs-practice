def count_by_extension(paths):
    result = {}

    for path in paths:
        name = path.split("/")[-1]

        if "." in name:
            extension = name.rsplit(".", 1)[1].lower()
        else:
            extension = ""
        
        if extension in result:
            result[extension] += 1
        else:
            result[extension] = 1
    return result

def deepest_path(paths):
    if len(paths) == 0:
        return ""

    deepest = paths[0]

    for path in paths:
        if path.count("/") > deepest.count("/"):
            deepest = path
        elif path.count("/") == deepest.count("/"):
            deepest = path
    return deepest

def human_size(n_bytes):
    units = ["Б", "КБ", "МБ", "ГБ", "ТБ"]

    size = n_bytes
    unit_index = 0

    while size >= 1024 and unit_index < 4:
        size = size / 1024
        unit_index += 1
    if unit_index == 0:
        return str(size) + " " + units[unit_index]
    else:
        return f"{size:.1f} {units[unit_index]}"