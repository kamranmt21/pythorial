# OS and Shutil Module:

import os

# os.getcwd:
print('> os.getcwd:')
print(os.getcwd())  # get Current Working Directory

# os.listdir:
print('> os.listdir:')
print(os.listdir())  # current path
print(os.listdir('practices'))  # desired path

############################################

import shutil

# shutil.move:
# print('> shutil.move:')
# shutil.move()  # will move a file. parameters: src: StrPath, dst: StrPath

# os.unlink:
# print('> os.unlink:')
# os.unlink()  # will delete a file. parameters: path

# os.rmdir:
# print('> os.rmdir:')
# os.rmdir()  # will remove an empty directory. parameters: path

# shutil.rmtree:
# print('> shutil.rmtree:')
# shutil.rmtree()  # will remove a directory with all subfiles and subdirectories. parameters: path

############################################

# import send2trash

# send2trash.send2trash:
# print('> send2trash.send2trash:')
# send2trash.send2trash()  # will send a file to trashbin, instead of complete remove from system. parameters: paths

############################################

# os.walk:
print('> os.walk:')
for folder, sub_folders, files in os.walk('.'):
    print(f'*Current folder: {folder}')
    print('subfolders: ')
    for sub in sub_folders:
        print(f'\t{sub}')
    print('files:')
    for file in files:
        print(f'\t{file}')

