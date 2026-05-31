from customtkinter import*
from PIL import Image,ImageFilter
class MainWindow(CTk):
    def __init__(self):
        super().__init__()
        self.geometry('700x400')
        self.title('Вхід')
        self.resizable(True,False)
        main_font=('Helvetrica',20,"bold")
        
         
        self.left_frame=CTkFrame(self)
        
        self.left_frame.pack(side='left',fill='both')
        self.img_ctk=CTkImage(light_image=Image.open(r"C:\Users\GameON\Downloads\bg.png"),size=(450,400))
        self.img_label=CTkLabel(self.left_frame,text='Welcome',image=self.img_ctk,font=("Helvetica",60,'bold'))
        self.img_label.pack()
        self.right_frame=CTkFrame(self)
        
        self.right_frame.pack_propagate(False)
        self.right_frame.pack(side="right",fill="both",expand="True")
        CTkLabel(self.right_frame,text="LogiTalk",font=main_font,text_color="#6753cc")

        self.name_entry=CTkEntry(self.right_frame,placeholder_text="ім'я",height=45,font=main_font,corner_radius=25,fg_color="black",border_color='black',text_color='#6753cc',placeholder_text_color="#6753cc")
        self.name_entry.pack(fill="x",pady=20,padx=10)
        self.btn_login=CTkButton(self.right_frame,text="Login",command=self.go_to_app)
        self.btn_login.pack(pady=20,padx=30)
    def wincreate(self):
         self.win=CTk()
         self.win.geometry("200x200") 
         self.win.mainloop()

    def go_to_app(self):
        self.env={"name":self.name_entry.get()}
        self.destroy()
if __name__=="__main__":
    MainWindow().mainloop()
