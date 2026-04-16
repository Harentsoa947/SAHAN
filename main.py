import customtkinter as ctk
from PIL import Image
from tkinter import filedialog
from overlay import LoadingOverlay
import sys, os

ctk.set_appearance_mode("dark")

def resource_path(path):
    try:
        base_path = sys._MEIPASS
    except:
        base_path = os.path.abspath(".")
    return os.path.join(base_path, path)


class SahanApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title("Sahan'AI")
        self.iconbitmap("images/logo.ico")
        self.configure(fg_color="#38293D")

        self.state("zoomed")
        self.update()

        self.screen_w = self.winfo_screenwidth()
        self.screen_h = self.winfo_screenheight()

        # ======================
        # BACKGROUND
        # ======================
        def resize_bg(path, w, h):
            img = Image.open(resource_path(path))
            img = img.resize((w, h), Image.Resampling.LANCZOS)
            return ctk.CTkImage(img, size=(w, h))

        self.img_left = resize_bg("images/fruits.png", self.screen_w // 2, self.screen_h)
        ctk.CTkLabel(self, image=self.img_left, text="").place(x=0, y=0)

        self.img_right = resize_bg("images/technology.png", self.screen_w // 2, self.screen_h)
        ctk.CTkLabel(self, image=self.img_right, text="").place(x=self.screen_w // 2, y=0)

        # ======================
        # CONTENT FIXE
        # ======================
        self.content = ctk.CTkFrame(
            self,
            width=600,
            height=550,
            fg_color="transparent",
            corner_radius=10
        )

        self.content.place(relx=0.5, rely=0.5, anchor="center")
        self.content.pack_propagate(False)

        # ======================
        # UI PRINCIPALE
        # ======================
        self.main_ui = ctk.CTkFrame(self.content, fg_color="transparent")
        self.main_ui.pack(fill="both", expand=True)

        self.logo_img = ctk.CTkImage(
            Image.open(resource_path("images/logo.png")),
            size=(90, 90)
        )

        ctk.CTkLabel(self.main_ui, image=self.logo_img, text="").pack(pady=(30, 15))

        ctk.CTkLabel(
            self.main_ui,
            text="Une solution rapide et pratique\npour identifier chaque fruit",
            font=("Segoe UI", 18, "bold"),
            text_color="white",
            wraplength=400,
            justify="center"
        ).pack(pady=15)

        ctk.CTkLabel(
            self.main_ui,
            text="Scannez, identifiez, découvrez les fruits grâce à l’IA.",
            font=("Segoe UI", 13),
            text_color="#cccccc"
        ).pack(pady=10)

        # ======================
        # BOUTONS
        # ======================
        btn_frame = ctk.CTkFrame(self.main_ui, fg_color="transparent")
        btn_frame.pack(pady=25)

        self.btn1 = ctk.CTkButton(
            btn_frame,
            text="SCANNER",
            fg_color="#209969",
            hover_color="#16a34a",
            width=150,
            height=45,
            command=self.action_scanner
        )
        self.btn1.pack(side="left", padx=10)

        self.btn2 = ctk.CTkButton(
            btn_frame,
            text="IMPORTER IMAGE",
            fg_color="#209969",
            hover_color="#16a34a",
            width=170,
            height=45,
            command=self.action_import
        )
        self.btn2.pack(side="left", padx=10)

        # ======================
        # OVERLAY
        # ======================
        self.overlay = LoadingOverlay(self.content, 700, 550)
        self.overlay.set_on_back(self.retour_interface)

    def action_scanner(self):
        print("Scanner lancé")

    def action_import(self):
        chemin = filedialog.askopenfilename(
            title="Choisir une image",
            filetypes=[("Images", "*.png *.jpg *.jpeg")]
        )

        if chemin:
            self.main_ui.pack_forget()
            self.overlay.show_loading()
            self.after(2000, lambda: self.overlay.show_result("POMME"))

    def retour_interface(self):
        self.overlay.hide_all()
        self.main_ui.pack(fill="both", expand=True)


if __name__ == "__main__":
    app = SahanApp()
    app.mainloop()