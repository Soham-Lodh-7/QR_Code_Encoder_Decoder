import os
import shutil
import tempfile

import customtkinter as ctk

from tkinter import filedialog, messagebox
from PIL import Image

from core.qr_encoder import generate_qr
from database.database import add_history


class EncoderPage(ctk.CTkFrame):

    def __init__(self, parent, show_home):
        super().__init__(parent)

        self.show_home = show_home
        self.generated_file = None

        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(2, weight=1)

        # Back button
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

        # Title
        self.title_label = ctk.CTkLabel(
            self,
            text="Generate QR Code",
            font=ctk.CTkFont(size=28, weight="bold")
        )
        self.title_label.grid(
            row=1,
            column=0,
            pady=(10, 20)
        )

        # Main content
        self.content_frame = ctk.CTkFrame(
            self,
            corner_radius=15
        )
        self.content_frame.grid(
            row=2,
            column=0,
            sticky="nsew",
            padx=30,
            pady=10
        )

        self.content_frame.grid_columnconfigure(0, weight=1)
        self.content_frame.grid_columnconfigure(1, weight=1)

        # Input section
        self.input_frame = ctk.CTkFrame(
            self.content_frame,
            fg_color="transparent"
        )
        self.input_frame.grid(
            row=0,
            column=0,
            sticky="nsew",
            padx=30,
            pady=30
        )

        self.input_label = ctk.CTkLabel(
            self.input_frame,
            text="Enter Text or URL",
            font=ctk.CTkFont(size=16, weight="bold")
        )
        self.input_label.pack(
            anchor="w",
            pady=(0, 10)
        )

        self.data_entry = ctk.CTkTextbox(
            self.input_frame,
            width=350,
            height=150
        )
        self.data_entry.pack(
            fill="x",
            pady=(0, 20)
        )

        self.error_label = ctk.CTkLabel(
            self.input_frame,
            text="Error Correction Level",
            font=ctk.CTkFont(size=16, weight="bold")
        )
        self.error_label.pack(
            anchor="w",
            pady=(0, 10)
        )

        self.error_level = ctk.CTkOptionMenu(
            self.input_frame,
            values=[
                "Low (L)",
                "Medium (M)",
                "Quartile (Q)",
                "High (H)"
            ]
        )
        self.error_level.set("High (H)")
        self.error_level.pack(
            fill="x",
            pady=(0, 20)
        )

        self.generate_button = ctk.CTkButton(
            self.input_frame,
            text="Generate QR Code",
            height=45,
            command=self.generate_qr_code
        )
        self.generate_button.pack(
            fill="x",
            pady=5
        )

        self.save_button = ctk.CTkButton(
            self.input_frame,
            text="Save QR Code",
            height=45,
            state="disabled",
            command=self.save_qr_code
        )
        self.save_button.pack(
            fill="x",
            pady=5
        )

        # Preview section
        self.preview_frame = ctk.CTkFrame(
            self.content_frame,
            corner_radius=15
        )
        self.preview_frame.grid(
            row=0,
            column=1,
            sticky="nsew",
            padx=30,
            pady=30
        )

        self.preview_label = ctk.CTkLabel(
            self.preview_frame,
            text="QR Preview",
            font=ctk.CTkFont(size=18, weight="bold")
        )
        self.preview_label.pack(
            pady=(25, 15)
        )

        self.qr_preview = ctk.CTkLabel(
            self.preview_frame,
            text="Generate a QR code to see preview"
        )
        self.qr_preview.pack(
            expand=True,
            padx=20,
            pady=20
        )

        self.status_label = ctk.CTkLabel(
            self.preview_frame,
            text="",
            font=ctk.CTkFont(size=13)
        )
        self.status_label.pack(
            pady=(0, 20)
        )

    def generate_qr_code(self):
        """Generate a temporary QR code for preview."""

        data = self.data_entry.get(
            "1.0",
            "end"
        ).strip()

        if not data:
            messagebox.showwarning(
                "Input Required",
                "Please enter some text or a URL."
            )
            return

        level_map = {
            "Low (L)": "L",
            "Medium (M)": "M",
            "Quartile (Q)": "Q",
            "High (H)": "H"
        }

        error_correction = level_map[
            self.error_level.get()
        ]

        try:
            # Create a temporary file for preview.
            temp_file = tempfile.NamedTemporaryFile(
                suffix=".png",
                delete=False
            )

            temp_file.close()

            self.generated_file = temp_file.name

            generate_qr(
                data,
                self.generated_file,
                error_correction
            )

            # Display preview
            image = Image.open(
                self.generated_file
            )

            image.thumbnail(
                (300, 300)
            )

            self.qr_image = ctk.CTkImage(
                light_image=image,
                dark_image=image,
                size=image.size
            )

            self.qr_preview.configure(
                image=self.qr_image,
                text=""
            )

            self.status_label.configure(
                text="QR code generated successfully."
            )

            self.save_button.configure(
                state="normal"
            )

            # Add generation to history
            add_history(
                "Generated",
                data,
                error_correction
            )

        except Exception as error:
            messagebox.showerror(
                "Generation Error",
                f"Unable to generate QR code.\n\n{error}"
            )

    def save_qr_code(self):
        """Save the temporary QR code permanently."""

        if not self.generated_file:
            messagebox.showwarning(
                "No QR Code",
                "Please generate a QR code first."
            )
            return

        if not os.path.isfile(
            self.generated_file
        ):
            messagebox.showerror(
                "Error",
                "The generated QR code is no longer available."
            )
            return

        save_path = filedialog.asksaveasfilename(
            title="Save QR Code",
            defaultextension=".png",
            filetypes=[
                ("PNG Image", "*.png"),
                ("JPEG Image", "*.jpg"),
                ("All Files", "*.*")
            ]
        )

        if not save_path:
            return

        try:
            shutil.copy2(
                self.generated_file,
                save_path
            )

            self.status_label.configure(
                text=f"QR code saved successfully."
            )

            messagebox.showinfo(
                "QR Code Saved",
                f"QR code saved successfully at:\n\n{save_path}"
            )

        except Exception as error:
            messagebox.showerror(
                "Save Error",
                f"Unable to save QR code.\n\n{error}"
            )