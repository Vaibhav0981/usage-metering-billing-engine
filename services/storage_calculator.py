def calculate_storage(files):
    return sum(file.file_size for file in files)