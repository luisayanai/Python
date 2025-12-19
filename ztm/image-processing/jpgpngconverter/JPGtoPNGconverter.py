from sys import argv
import os
from PIL import Image

# grab arguments
og_folder = argv[1]
new_folder = argv[2]

# check if new folder already exists. If not, create it
if not os.path.isdir('./'+new_folder):
    os.mkdir(new_folder)
    print(f'Directory {new_folder} created')

# loop through the og folder
for file in os.scandir(og_folder):
    file_path = os.path.join(file)
    # get file's name (to save it in the new folder)
    file_name_jpg = os.path.basename(file_path)
    file_name_raw = os.path.splitext(file_name_jpg)[0]

    img = Image.open(file_path)
    # convert to png
    # save to new folder
    new_path = f'./{new_folder}/{file_name_raw}.png'
    #open(new_path,'w')
    converted_img = img.save(new_path, 'png')