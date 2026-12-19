from database.database import initialize_database
from gui.home import QRCodeApp


initialize_database()

app = QRCodeApp()
app.mainloop()