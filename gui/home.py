import customtkinter as ctk

from gui.encoder import EncoderPage
from gui.decoder import DecoderPage
from gui.history import HistoryPage

class QRCodeApp(ctk.CTk):

    def __init__(self):
        super().__init__()

        # Window configuration
        self.title("QR Code Encoder & Decoder")
        self.geometry("900x600")
        self.minsize(800, 500)

        # Appearance
        ctk.set_appearance_mode("dark")
        ctk.set_default_color_theme("blue")

        # Main container
        self.main_frame = ctk.CTkFrame(
            self,
            corner_radius=20
        )
        self.main_frame.pack(
            fill="both",
            expand=True,
            padx=30,
            pady=30
        )

        # Show Home
        self.show_home()

    def show_home(self):
        """Display the home screen."""

        self.clear_screen()

        self.title_label = ctk.CTkLabel(
            self.main_frame,
            text="QR Code Encoder & Decoder",
            font=ctk.CTkFont(
                size=32,
                weight="bold"
            )
        )
        self.title_label.pack(pady=(60, 10))

        self.subtitle_label = ctk.CTkLabel(
            self.main_frame,
            text="Generate, decode and manage QR codes easily",
            font=ctk.CTkFont(size=16)
        )
        self.subtitle_label.pack(pady=(0, 50))

        # Button frame
        self.button_frame = ctk.CTkFrame(
            self.main_frame,
            fg_color="transparent"
        )
        self.button_frame.pack()

        # Generate
        self.generate_button = ctk.CTkButton(
            self.button_frame,
            text="Generate QR Code",
            width=220,
            height=55,
            font=ctk.CTkFont(
                size=16,
                weight="bold"
            ),
            command=self.show_encoder
        )
        self.generate_button.grid(
            row=0,
            column=0,
            padx=15,
            pady=15
        )

        # Decode
        self.decode_button = ctk.CTkButton(
            self.button_frame,
            text="Decode QR Code",
            width=220,
            height=55,
            font=ctk.CTkFont(
                size=16,
                weight="bold"
            ),
            command=self.show_decoder
        )
        self.decode_button.grid(
            row=0,
            column=1,
            padx=15,
            pady=15
        )

        # History
        self.history_button = ctk.CTkButton(
            self.button_frame,
            text="History",
            width=220,
            height=55,
            font=ctk.CTkFont(
                size=16,
                weight="bold"
            ),
            command=self.show_history
        )
        self.history_button.grid(
            row=1,
            column=0,
            columnspan=2,
            padx=15,
            pady=15
        )

        # Footer
        self.footer_label = ctk.CTkLabel(
            self.main_frame,
            text="Python QR Code Project",
            font=ctk.CTkFont(size=13)
        )
        self.footer_label.pack(
            side="bottom",
            pady=25
        )

    def show_encoder(self):
        """Open the QR encoder page."""

        self.clear_screen()

        self.encoder_page = EncoderPage(
            self.main_frame,
            self.show_home
        )

        self.encoder_page.pack(
            fill="both",
            expand=True
        )

    def show_decoder(self):
        """Open the QR decoder page."""

        self.clear_screen()

        self.decoder_page = DecoderPage(
            self.main_frame,
            self.show_home
        )

        self.decoder_page.pack(
            fill="both",
            expand=True
        )

    def show_history(self):
        """Open the QR history page."""

        self.clear_screen()

        self.history_page = HistoryPage(
            self.main_frame,
            self.show_home
        )

        self.history_page.pack(
            fill="both",
            expand=True
        )

    def clear_screen(self):
        """Remove all widgets from the main container."""

        for widget in self.main_frame.winfo_children():
            widget.destroy()


if __name__ == "__main__":
    app = QRCodeApp()
    app.mainloop()