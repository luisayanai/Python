from PIL import Image, ImageFilter

img_mamaco = Image.open('./mamaco.jpg')

print(img_mamaco.size)
new_image = img_mamaco.resize((500,500)) # if we just resize it, we lose resolution and the photo gets squished 
new_image.save('mamaco_resized.png', 'png')
img_mamaco.thumbnail((500,500))
img_mamaco.save('mamaco_resized2.png', 'png')
