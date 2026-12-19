import customtkinter as ctk
from tkinter import filedialog, messagebox
from PIL import Image

from core.qr_decoder import decode_qr
from database.database import add_history


class DecoderPage(ctk.CTkFrame):

    def __init__(self, parent, show_home):
        super().__init__(parent)

        self.show_home = show_home
        self.selected_file = None

        # Configure columns
        self.grid_columnconfigure(0, weight=1)
        self.grid_columnconfigure(1, weight=1)

        # -------------------------
        # Back Button
        # -------------------------

        self.back_button = ctk.CTkButton(
            self,
            text="← Back",
            width=100,
            command=self.show_home
        )

        self.back_button.grid(
            row=0,
            column=0,
            sticky="w",
            padx=30,
            pady=(25, 10)
        )

        # -------------------------
        # Title
        # -------------------------

        self.title_label = ctk.CTkLabel(
            self,
            text="Decode QR Code",
            font=ctk.CTkFont(
                size=28,
                weight="bold"
            )
        )

        self.title_label.grid(
            row=1,
            column=0,
            columnspan=2,
            pady=(10, 30)
        )

        # -------------------------
        # Left Frame
        # -------------------------

        self.input_frame = ctk.CTkFrame(
            self,
            corner_radius=15
        )

        self.input_frame.grid(
            row=2,
            column=0,
            sticky="nsew",
            padx=(30, 15),
            pady=10
        )

        self.input_frame.grid_columnconfigure(
            0,
            weight=1
        )

        self.select_label = ctk.CTkLabel(
            self.input_frame,
            text="Select QR Image",
            font=ctk.CTkFont(
                size=18,
                weight="bold"
            )
        )

        self.select_label.pack(
            anchor="w",
            padx=25,
            pady=(25, 15)
        )

        # Select image button

        self.select_button = ctk.CTkButton(
            self.input_frame,
            text="Choose QR Image",
            height=45,
            font=ctk.CTkFont(
                size=15,
                weight="bold"
            ),
            command=self.select_image
        )

        self.select_button.pack(
            padx=25,
            pady=10,
            fill="x"
        )

        # Selected file label

        self.file_label = ctk.CTkLabel(
            self.input_frame,
            text="No image selected",
            font=ctk.CTkFont(size=13),
            wraplength=350
        )

        self.file_label.pack(
            padx=25,
            pady=(10, 25)
        )

        # Decode button

        self.decode_button = ctk.CTkButton(
            self.input_frame,
            text="Decode QR Code",
            height=45,
            font=ctk.CTkFont(
                size=15,
                weight="bold"
            ),
            state="disabled",
            command=self.decode
        )

        self.decode_button.pack(
            padx=25,
            pady=(10, 25),
            fill="x"
        )

        # -------------------------
        # Right Frame
        # -------------------------

        self.result_frame = ctk.CTkFrame(
            self,
            corner_radius=15
        )

        self.result_frame.grid(
            row=2,
            column=1,
            sticky="nsew",
            padx=(15, 30),
            pady=10
        )

        self.result_title = ctk.CTkLabel(
            self.result_frame,
            text="Decoded Result",
            font=ctk.CTkFont(
                size=18,
                weight="bold"
            )
        )

        self.result_title.pack(
            pady=(25, 15)
        )

        # Image preview

        self.preview_label = ctk.CTkLabel(
            self.result_frame,
            text="QR image preview will appear here.",
            font=ctk.CTkFont(size=14)
        )

        self.preview_label.pack(
            pady=10
        )

        # Result text box

        self.result_text = ctk.CTkTextbox(
            self.result_frame,
            height=120,
            font=ctk.CTkFont(size=14)
        )

        self.result_text.pack(
            padx=25,
            pady=(15, 25),
            fill="both",
            expand=True
        )

        self.result_text.insert(
            "1.0",
            "Decoded data will appear here."
        )

        self.result_text.configure(
            state="disabled"
        )

    # =====================================================
    # Select Image
    # =====================================================

    def select_image(self):
        """Allow the user to select a QR image."""

        file_path = filedialog.askopenfilename(
            title="Select QR Code Image",
            filetypes=[
                ("Image Files", "*.png *.jpg *.jpeg *.bmp"),
                ("PNG Image", "*.png"),
                ("JPEG Image", "*.jpg *.jpeg"),
                ("All Files", "*.*")
            ]
        )

        if not file_path:
            return

        self.selected_file = file_path

        self.file_label.configure(
            text=file_path
        )

        self.decode_button.configure(
            state="normal"
        )

        # Show image preview

        try:
            image = Image.open(file_path)

            image.thumbnail((280, 220))

            self.preview_image = ctk.CTkImage(
                light_image=image,
                dark_image=image,
                size=image.size
            )

            self.preview_label.configure(
                image=self.preview_image,
                text=""
            )

        except Exception:
            self.preview_label.configure(
                image=None,
                text="Unable to preview image."
            )

    # =====================================================
    # Decode QR
    # =====================================================

    def decode(self):
        """Decode the selected QR image."""

        if not self.selected_file:
            messagebox.showwarning(
                "Image Required",
                "Please select a QR code image first."
            )
            return

        try:

            data, message = decode_qr(
                self.selected_file
            )

            # Enable result textbox

            self.result_text.configure(
                state="normal"
            )

            self.result_text.delete(
                "1.0",
                "end"
            )

            if data:

                self.result_text.insert(
                    "1.0",
                    data
                )

                add_history(
                    "Decoded",
                    data
                )

                messagebox.showinfo(
                    "Success",
                    "QR code decoded successfully!"
                )

            else:

                self.result_text.insert(
                    "1.0",
                    message
                )

                messagebox.showwarning(
                    "Decode Failed",
                    message
                )

            self.result_text.configure(
                state="disabled"
            )

        except Exception as error:

            self.result_text.configure(
                state="normal"
            )

            self.result_text.delete(
                "1.0",
                "end"
            )

            self.result_text.insert(
                "1.0",
                f"Error: {error}"
            )

            self.result_text.configure(
                state="disabled"
            )

            messagebox.showerror(
                "Decode Error",
                f"Could not decode the QR code.\n\n{error}"
            )