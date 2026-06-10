# checker.py

from signatures import FILE_SIGNATURES

def check_file(file_path, header):
    
    # Extension
    ext = file_path.split('.')[-1].lower()
    
    # compare to every  signature
    for magic, (file_type, true_ext) in FILE_SIGNATURES.items():
        
        if header.startswith(magic):
            
            if ('.' + ext) == true_ext:
                return f"✅ SAFE   : {file_type}"
            else:
                return f"⚠️ WARNING: File is {file_type} but has .{ext} extension!"
    
    return "❓ UNKNOWN: File type not found in database"