from tkinter import *
from tkinter import filedialog
from PIL import Image, ImageGrab, ImageTk

def upload_image():
    image_path = filedialog.askopenfilename(title='Select and image', initialdir='C:/Pictures', filetypes=[("Image Files", "*.png;*.jpg;*.jpeg")])
    opn_img = Image.open(image_path)
    img_width, img_height = opn_img.size
    if img_width > WIDTH or img_height > HEIGHT:
        while img_width > WIDTH or img_height > HEIGHT:
            img_width *= .99
            img_height *= .99
        opn_img = opn_img.resize((round(img_width),round(img_height)))

    wm_path = filedialog.askopenfilename(title='Select your watermark', initialdir='C:/Pictures', filetypes=[("Image Files", "*.png;*.jpg;*.jpeg")])
    wm_img = Image.open(wm_path).convert('RGBA')
    wm_img_width, wm_img_height = wm_img.size
    if wm_img_width < opn_img.width or wm_img_height < opn_img.height:
        while wm_img_width < opn_img.width or wm_img_height < opn_img.height:
            wm_img_width *= 1.01
            wm_img_height *= 1.01
        wm_img = wm_img.resize((round(wm_img_width),round(wm_img_height)))
    wm_data = wm_img.getdata()
    new_data = []
    for item in wm_data:
        if item[0] == 0 and item[1] == 0 and item[2] == 0:  # finding black colour by its RGB value
        # storing a transparent value when we find a black colour
            new_data.append((255, 255, 255, 0))
        else:
            new_data.append(item)  # other colours remain unchanged
    wm_img.putdata(new_data) 
    alpha = int(float(40)* 255 /100)
    alpha_channel = wm_img.split()[-1]
    alpha_channel = alpha_channel.point(lambda p: p * alpha // 255)
    wm_img.putalpha(alpha_channel)
    opn_img.paste(wm_img,(round((opn_img.width - wm_img.width)/2),round((opn_img.height - wm_img.height)/2)),wm_img)
    img = ImageTk.PhotoImage(opn_img)

    canvas.img = img
    canvas.create_image(WIDTH/2, HEIGHT/2, image=img, anchor=CENTER)

def save_image():
    save_path = filedialog.asksaveasfilename(title='Save File As', initialdir='C:/Pictures', defaultextension='.jpg', filetypes=(
        ('JPEG', ('*.jpg', '*.jpeg', '*.jpe')), ('PNG', '*.png'), ('BMP', ('*.bmp', '*.jdib')), ('GIF', '*.gif')))
    x = window.winfo_rootx() + canvas.winfo_x()
    y = window.winfo_rooty() + canvas.winfo_y()
    x1 = x + canvas.winfo_width()
    y1 = y + canvas.winfo_height()
    img = ImageGrab.grab(bbox=(x,y,x1,y1))
    img.save(save_path)

WIDTH, HEIGHT = 1920, 1080

window = Tk()
window.title("Watermarking App") # Setting a title
window.minsize(width=WIDTH, height=HEIGHT) # Setting the window size

canvas = Canvas(window, width=WIDTH, height=HEIGHT, bg='white')
canvas.pack()

img_button = Button(text="Select Image", command=upload_image)
img_button.pack()
save_button = Button(text="Save Image", command=save_image)
save_button.pack()


image_label = Label(canvas)

window.mainloop()