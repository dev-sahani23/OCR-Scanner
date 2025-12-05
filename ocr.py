import customtkinter as ctk
from tkinter import filedialog, messagebox
from PIL import Image, ImageTk
import pytesseract
import traceback
import threading
import os

# UB Mannheim Tesseract path for Windows
pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

# Set theme
ctk.set_appearance_mode("System")  # Modes: "System" (standard), "Dark", "Light"
ctk.set_default_color_theme("blue")  # Themes: "blue" (standard), "green", "dark-blue"

class OCRApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title("OCR Scanner — Text Extraction Tool")
        self.geometry("900x700")
        self.current_image = None
        
        # Configure grid layout (4x4)
        self.grid_columnconfigure(1, weight=1)
        self.grid_columnconfigure((2, 3), weight=0)
        self.grid_rowconfigure((0, 1, 2), weight=1)

        # Sidebar
        self.sidebar_frame = ctk.CTkFrame(self, width=140, corner_radius=0)
        self.sidebar_frame.grid(row=0, column=0, rowspan=4, sticky="nsew")
        self.sidebar_frame.grid_rowconfigure(4, weight=1)

        self.logo_label = ctk.CTkLabel(self.sidebar_frame, text="OCR Scanner", font=ctk.CTkFont(size=20, weight="bold"))
        self.logo_label.grid(row=0, column=0, padx=20, pady=(20, 10))

        self.sidebar_button_1 = ctk.CTkButton(self.sidebar_frame, text="Select Image", command=self.select_image)
        self.sidebar_button_1.grid(row=1, column=0, padx=20, pady=10)

        self.sidebar_button_2 = ctk.CTkButton(self.sidebar_frame, text="Copy Text", command=self.copy_text, state="disabled")
        self.sidebar_button_2.grid(row=2, column=0, padx=20, pady=10)

        self.sidebar_button_3 = ctk.CTkButton(self.sidebar_frame, text="Clear", command=self.clear_all, fg_color="transparent", border_width=2, text_color=("gray10", "#DCE4EE"))
        self.sidebar_button_3.grid(row=3, column=0, padx=20, pady=10)

        self.appearance_mode_label = ctk.CTkLabel(self.sidebar_frame, text="Appearance Mode:", anchor="w")
        self.appearance_mode_label.grid(row=5, column=0, padx=20, pady=(10, 0))
        self.appearance_mode_optionemenu = ctk.CTkOptionMenu(self.sidebar_frame, values=["Light", "Dark", "System"],
                                                                       command=self.change_appearance_mode_event)
        self.appearance_mode_optionemenu.grid(row=6, column=0, padx=20, pady=(10, 10))
        
        # Main Content Area
        
        # Image Preview
        self.image_preview_frame = ctk.CTkFrame(self)
        self.image_preview_frame.grid(row=0, column=1, padx=(20, 20), pady=(20, 10), sticky="nsew")
        self.image_preview_frame.grid_rowconfigure(0, weight=1)
        self.image_preview_frame.grid_columnconfigure(0, weight=1)
        
        self.image_label = ctk.CTkLabel(self.image_preview_frame, text="No Image Selected", font=ctk.CTkFont(size=14))
        self.image_label.grid(row=0, column=0, padx=20, pady=20)
        
        # Extracted Text
        self.text_frame = ctk.CTkFrame(self)
        self.text_frame.grid(row=1, column=1, padx=(20, 20), pady=(10, 20), sticky="nsew")
        self.text_frame.grid_rowconfigure(0, weight=1)
        self.text_frame.grid_columnconfigure(0, weight=1)

        self.textbox = ctk.CTkTextbox(self.text_frame, width=250, font=ctk.CTkFont(size=14))
        self.textbox.grid(row=0, column=0, padx=10, pady=10, sticky="nsew")
        
        # Status Bar
        self.status_label = ctk.CTkLabel(self, text="Ready", anchor="w")
        self.status_label.grid(row=3, column=1, padx=20, pady=10, sticky="ew")

        # Set default values
        self.appearance_mode_optionemenu.set("System")

    def change_appearance_mode_event(self, new_appearance_mode: str):
        ctk.set_appearance_mode(new_appearance_mode)

    def select_image(self):
        filepath = filedialog.askopenfilename(
            filetypes=[("Image Files", "*.png *.jpg *.jpeg *.bmp *.tif *.tiff")]
        )
        if not filepath:
            return

        # Run OCR in background thread
        thread = threading.Thread(target=self.process_image, args=(filepath,))
        thread.daemon = True
        thread.start()

    def process_image(self, filepath):
        try:
            self.status_label.configure(text="Processing...", text_color="blue")
            self.update()
            
            img = Image.open(filepath).convert("RGB")
            self.current_image = img
            
            # Resize for display while maintaining aspect ratio
            display_size = (400, 400)
            img_copy = img.copy()
            img_copy.thumbnail(display_size)
            
            # Create CTkImage
            self.tk_image = ctk.CTkImage(light_image=img_copy, dark_image=img_copy, size=img_copy.size)
            
            self.image_label.configure(image=self.tk_image, text="")
            
            self.textbox.delete("0.0", "end")
            
            text = pytesseract.image_to_string(img, lang="eng")

            if text.strip() == "":
                self.status_label.configure(text="No text detected in the image.", text_color="orange")
            else:
                self.textbox.insert("0.0", text)
                self.status_label.configure(text=f"OCR Complete - {len(text)} characters extracted", text_color="green")
                self.sidebar_button_2.configure(state="normal")
                self.sidebar_button_3.configure(state="normal")

        except pytesseract.TesseractNotFoundError:
            self.status_label.configure(text="Tesseract Not Found", text_color="red")
            messagebox.showerror(
                "Tesseract Not Found",
                "Tesseract is not installed or the path is incorrect.\n\n"
                "Expected Path:\nC:\\Program Files\\Tesseract-OCR\\tesseract.exe"
            )
        except Exception as e:
            self.status_label.configure(text="OCR Failed", text_color="red")
            messagebox.showerror("OCR Failed", f"{e}\n\n{traceback.format_exc()}")

    def copy_text(self):
        text_content = self.textbox.get("0.0", "end").strip()
        if text_content:
            self.clipboard_clear()
            self.clipboard_append(text_content)
            self.status_label.configure(text="Text copied to clipboard!", text_color="green")
            self.after(2000, lambda: self.status_label.configure(text="Ready", text_color=("gray10", "#DCE4EE")))

    def clear_all(self):
        self.current_image = None
        self.image_label.configure(image=None, text="No Image Selected")
        self.textbox.delete("0.0", "end")
        self.sidebar_button_2.configure(state="disabled")
        self.status_label.configure(text="Ready", text_color=("gray10", "#DCE4EE"))

if __name__ == "__main__":
    app = OCRApp()
    app.mainloop()
