import customtkinter as ctk

from tkinter import messagebox

from database.database import get_history, clear_history


class HistoryPage(ctk.CTkFrame):

    def __init__(self, parent, show_home):
        super().__init__(parent)

        self.show_home = show_home

        # Configure main layout
        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(2, weight=1)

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
            text="QR Code History",
            font=ctk.CTkFont(
                size=28,
                weight="bold"
            )
        )

        self.title_label.grid(
            row=1,
            column=0,
            pady=(10, 20)
        )

        # -------------------------
        # History Container
        # -------------------------

        self.history_frame = ctk.CTkScrollableFrame(
            self,
            corner_radius=15
        )

        self.history_frame.grid(
            row=2,
            column=0,
            sticky="nsew",
            padx=30,
            pady=10
        )

        self.history_frame.grid_columnconfigure(
            0,
            weight=0,
            minsize=50
        )

        self.history_frame.grid_columnconfigure(
            1,
            weight=0,
            minsize=120
        )

        self.history_frame.grid_columnconfigure(
            2,
            weight=1,
            minsize=250
        )

        self.history_frame.grid_columnconfigure(
            3,
            weight=0,
            minsize=100
        )

        self.history_frame.grid_columnconfigure(
            4,
            weight=0,
            minsize=180
        )

        # -------------------------
        # Bottom Buttons
        # -------------------------

        self.button_frame = ctk.CTkFrame(
            self,
            fg_color="transparent"
        )

        self.button_frame.grid(
            row=3,
            column=0,
            pady=(10, 25)
        )

        self.clear_button = ctk.CTkButton(
            self.button_frame,
            text="Clear History",
            width=160,
            height=40,
            command=self.clear_all_history
        )

        self.clear_button.grid(
            row=0,
            column=0,
            padx=10
        )

        self.refresh_button = ctk.CTkButton(
            self.button_frame,
            text="Refresh",
            width=160,
            height=40,
            command=self.load_history
        )

        self.refresh_button.grid(
            row=0,
            column=1,
            padx=10
        )

        # Load database records
        self.load_history()

    # =====================================================
    # Load History
    # =====================================================

    def load_history(self):
        """Load history records from the SQLite database."""

        # Remove existing widgets
        for widget in self.history_frame.winfo_children():
            widget.destroy()

        records = get_history()

        # -------------------------
        # No Records
        # -------------------------

        if not records:

            empty_label = ctk.CTkLabel(
                self.history_frame,
                text="No QR code history available.",
                font=ctk.CTkFont(size=16)
            )

            empty_label.grid(
                row=0,
                column=0,
                columnspan=5,
                pady=50
            )

            return

        # -------------------------
        # Header
        # -------------------------

        headers = [
            "ID",
            "Operation",
            "Data",
            "Error Level",
            "Timestamp"
        ]

        for column, header in enumerate(headers):

            label = ctk.CTkLabel(
                self.history_frame,
                text=header,
                font=ctk.CTkFont(
                    size=14,
                    weight="bold"
                ),
                anchor="w"
            )

            label.grid(
                row=0,
                column=column,
                padx=10,
                pady=12,
                sticky="w"
            )

        # -------------------------
        # Records
        # -------------------------

        for row_number, record in enumerate(
            records,
            start=1
        ):

            record_id = record[0]
            operation = record[1]
            data = record[2]
            error_level = record[3]
            timestamp = record[4]

            values = [
                str(record_id),
                operation,
                data,
                error_level if error_level else "-",
                timestamp
            ]

            for column, value in enumerate(values):

                label = ctk.CTkLabel(
                    self.history_frame,
                    text=value,
                    font=ctk.CTkFont(size=13),
                    anchor="w"
                )

                label.grid(
                    row=row_number,
                    column=column,
                    padx=10,
                    pady=10,
                    sticky="w"
                )

    # =====================================================
    # Clear History
    # =====================================================

    def clear_all_history(self):
        """Delete all history records after confirmation."""

        records = get_history()

        if not records:

            messagebox.showinfo(
                "History",
                "There is no history to clear."
            )

            return

        confirmation = messagebox.askyesno(
            "Clear History",
            "Are you sure you want to delete all history?"
        )

        if not confirmation:
            return

        clear_history()

        self.load_history()

        messagebox.showinfo(
            "History Cleared",
            "All history records have been deleted."
        )