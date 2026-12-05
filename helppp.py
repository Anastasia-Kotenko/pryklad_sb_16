from customtkinter import *
from PIL import Image
from customtkinter import CTkFrame
from numpy.ma.extras import column_stack

wikno = CTk()
wikno.geometry("600x600")
wikno.title("|-|")

img = Image.open("kitty.jpg")
img_ctk = CTkImage(light_image=img, size=(400,400))

label = CTkLabel(wikno, text="", image=img_ctk)
label.pack(side = "bottom",pady=10)

set_frame = CTkFrame(wikno)
set_frame.pack( pady=20)

btn_rotate = CTkButton(set_frame, text="повернути на 90")
btn_rotate.grid(row=10, column=4, padx=10)

btn_l = CTkButton(set_frame, text="ЧБ")
btn_l.grid(row=0, column=1, padx=10)

btn_blur = CTkButton(set_frame)
btn_blur.grid(row=0, column=2, padx=10)

label = CTkLabel(set_frame, text="контраст")
label.place(x = 200,y = 10)

wikno.mainloop()