from tkinter import *
from tkinter import filedialog
from PyPDF2 import PdfReader
from pypdf.errors import PdfReadError
import pyttsx3

def upload_pdf():
    pdf_check = False
    while pdf_check == False:
        pdf_path = filedialog.askopenfilename(title='Select a PDF', initialdir='C:/Documents', filetypes=[("PDF Files", "*.pdf")])
        try:
            reader = PdfReader(pdf_path)
            text = ''
            info_text = canvas.create_text(WIDTH/2, HEIGHT/2, text='Uploading PDF...', font=('Times New Roman', 24), anchor='center')
            pdf_check = True
        except PdfReadError:
            canvas.delete(info_text)
            error_txt = "Error reading PDF file. It might be corrupted or encrypted."
            info_text = canvas.create_text(WIDTH/2, HEIGHT/2, text=error_txt, font=('Times New Roman', 24), anchor='center')
        except Exception as e:
            canvas.delete(info_text)
            error_txt = f"An unexpected error occurred during text extraction: {e}"
            info_text = canvas.create_text(WIDTH/2, HEIGHT/2, text=error_txt, font=('Times New Roman', 24), anchor='center')
    for num_pages in range(len(reader.pages)):
        page = reader.pages[num_pages]
        text += page.extract_text()
    engine = pyttsx3.init()
    save_path = filedialog.asksaveasfilename(title='Save location', initialdir='C:/Music', filetypes=[("Audio files", "*.mp3")], defaultextension='.mp3')
    canvas.delete(info_text)
    info_text = canvas.create_text(WIDTH/2, HEIGHT/2, text='Converting to MP3...', font=('Times New Roman', 24), anchor='center')
    try:
        engine.save_to_file(text, save_path)
        engine.runAndWait()
        engine.stop()
        canvas.delete(info_text)
        info_text = canvas.create_text(WIDTH/2, HEIGHT/2, text='Finished!', font=('Times New Roman', 24), anchor='center')
    except Exception as e:
        canvas.delete(info_text)
        error_txt = f"An error occurred during audio generation: {e}"
        info_text = canvas.create_text(WIDTH/2, HEIGHT/2, text=error_txt, font=('Times New Roman', 24), anchor='center')    

WIDTH, HEIGHT = 1920, 1080

window = Tk()
window.title("PDF to Audio App") # Setting a title
window.minsize(width=WIDTH, height=HEIGHT) # Setting the window size

canvas = Canvas(window, width=WIDTH, height=HEIGHT, bg='white')
canvas.pack()

pdf_button = Button(text="Select PDF", command=upload_pdf)
pdf_button.pack()

window.mainloop()