FILE_SIGNATURES = {
    # Images
    b'\xFF\xD8\xFF': ('JPEG Image', '.jpg'),
    b'\x89PNG':      ('PNG Image', '.png'),
    b'GIF8':         ('GIF Image', '.gif'),
    b'BM':           ('BMP Image', '.bmp'),

    # Documents
    b'%PDF':         ('PDF File', '.pdf'),
    b'PK\x03\x04':  ('ZIP / DOCX / XLSX', '.zip'),

    # Executables 
    b'MZ':           ('Windows EXE - DANGER!', '.exe'),
    b'\x7fELF':      ('Linux ELF Executable', '.elf'),

    # Audio/Video
    b'ID3':          ('MP3 Audio', '.mp3'),
    b'RIFF':         ('WAV Audio / AVI Video', '.wav'),

    # Archives
    b'Rar!':         ('RAR Archive', '.rar'),
    b'\x1f\x8b':    ('GZIP Archive', '.gz'),
    
}