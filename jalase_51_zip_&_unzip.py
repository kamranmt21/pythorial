import zipfile

with open('jalase_51_file_1.txt', 'w') as f:
    f.write('something')

with open('jalase_51_file_2.txt', 'w') as f:
    f.write('something else')

with zipfile.ZipFile('jalase_51_compressed_file.zip' ,mode='w') as compressing_obj:
    compressing_obj.write('jalase_51_file_1.txt', compress_type=zipfile.ZIP_DEFLATED)
    compressing_obj.write('jalase_51_file_2.txt', compress_type=zipfile.ZIP_DEFLATED)

with zipfile.ZipFile('jalase_51_compressed_file.zip' ,mode='r') as compressed_obj:
    # procedure 1:
    # for f in compressed_obj.namelist():
    #     compressed_obj.extract(f)

    # procedure 2:
    compressed_obj.extractall('jalase_51_files')

