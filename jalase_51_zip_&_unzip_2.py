import shutil

shutil.make_archive('jalase_51_compressed_file', 'zip', 'jalase_51_files')

shutil.unpack_archive('jalase_51_compressed_file.zip', 'jalase_51_files', 'zip')

