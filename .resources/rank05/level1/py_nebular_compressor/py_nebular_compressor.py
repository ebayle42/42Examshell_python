def py_nebular_compressor(action: str, data: str) -> str:
    if action not in ("compress", "decompress"):
        return "Error"
    if data == "":
        return ""
    result = ""
    i = 0
    if action == "compress":
        while i < len(data):
            j = i
            while j < len(data) and data[j] == data[i] and j - i < 9:
                j += 1
            count = j - i
            result += data[i] + (str(count) if count > 1 else "")
            i = j
        return result
    while i < len(data):
        char = data[i]
        i += 1
        count = 1
        if i < len(data) and data[i].isdigit():
            count = int(data[i])
            i += 1
        result += char * count
    return result
