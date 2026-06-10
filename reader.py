def read_bytes(file_path):
    # file open the binary mode 
    with open(file_path, 'rb') as f:
    
        header = f.read(8)
    return header