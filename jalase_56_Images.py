from PIL import Image

obj = Image.open(r'C:\Users\DESKTOP-NV115U\Downloads\e98ff253-2509-36dd-808d-1e1cfdf75410.png')

# obj.show()

print(f'Name: {obj.filename} - Size: {obj.size} - format: {obj.format_description}') 

cropped_obj = obj.rotate(30)

cropped_obj = cropped_obj.crop((0,0,200,200))

cropped_obj = cropped_obj.resize((100,100))

# cropped_obj.show()

obj_2 = Image.open(r'C:\Users\DESKTOP-NV115U\Downloads\0ee80418-2a84-3e64-90e1-bb3e38a36c40.jpg')

obj_2.paste(cropped_obj, (50,200))

obj_2.putalpha(120)

obj_2.show()

