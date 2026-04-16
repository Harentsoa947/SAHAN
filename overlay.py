import customtkinter as ctk
from PIL import Image

class LoadingOverlay:
    def __init__(self, parent, w, h):
        self.parent = parent
        self.on_back = lambda: None

        # FRAME PRINCIPAL
        self.frame = ctk.CTkFrame(
            parent,
            width=w,
            height=h,
            fg_color="white",
            corner_radius=10
        )

        self.frame.place_forget()
        self.frame.pack_propagate(False)

        # LOADING TEXT
        self.label = ctk.CTkLabel(
            self.frame,
            text="Analyse en cours...",
            font=("Segoe UI", 18, "bold"),
            text_color="#22c55e",
            anchor="center"
        )

        # RESULT TEXT
        self.result = ctk.CTkLabel(
            self.frame,
            text="",
            font=("Segoe UI", 30, "bold"),
            text_color="#22c55e",
            anchor="center"
        )

        # BACK BUTTON ICON
        self.icon_back = ctk.CTkImage(
            Image.open("images/Arrow left-circle.png"),
            size=(20, 20)
        )

        self.btn_back = ctk.CTkButton(
            self.frame,
            text=" Retour",
            image=self.icon_back,
            compound="left",
            fg_color="#209969",
            hover_color="#16a34a",
            command=self.handle_back
        )

        self.dots = 0

    def set_on_back(self, callback):
        self.on_back = callback

    def handle_back(self):
        self.hide_all()
        self.on_back()

    def animate(self):
        self.dots = (self.dots + 1) % 4
        self.label.configure(text="Analyse en cours" + "." * self.dots)
        self.parent.after(400, self.animate)

    # ======================
    # LOADING
    # ======================
    def show_loading(self):
        self.frame.place(relx=0.5, rely=0.5, anchor="center")

        self.result.pack_forget()
        self.btn_back.pack_forget()

        self.label.configure(anchor="center")
        self.label.pack(expand=True, fill="both")

        self.animate()

    # ======================
    # RESULT
    # ======================
    def show_result(self, text):
     self.label.pack_forget()

     self.result.configure(text=text, anchor="center")

    # centre le texte
     self.result.pack(expand=True)

    # bouton toujours en bas
     self.btn_back.pack(side="bottom", pady=20)
    # ======================
    # HIDE
    # ======================
    def hide_all(self):
        self.frame.place_forget()
        self.label.pack_forget()
        self.result.pack_forget()
        self.btn_back.pack_forget()