import yt_dlp
import os
import tkinter as tk
from tkinter import messagebox

# Ruta donde se guardan los archivos
carpeta_salida = r'C:\Users\54116\Desktop\pajet\hermetica'
ffmpeg_path = r'C:\Users\54116\Desktop\ffmpeg\bin\ffmpeg.exe'

os.makedirs(carpeta_salida, exist_ok=True)

def descargar():
    url = entry.get().strip()
    if not url:
        messagebox.showerror("Error", "Pegá una URL de YouTube.")
        return

    opciones = {
        'format': 'bestaudio/best',
        'outtmpl': os.path.join(carpeta_salida, '%(title)s.%(ext)s'),
        'writethumbnail': True,
        'postprocessors': [
            {
                'key': 'FFmpegExtractAudio',
                'preferredcodec': 'mp3',
                'preferredquality': '192',
            },
            {
                'key': 'EmbedThumbnail',
            },
            {
                'key': 'FFmpegMetadata',
            }
        ],
        'ffmpeg_location': ffmpeg_path,
        'noplaylist': False,
        'ignoreerrors': False,
        'verbose': True,
        'prefer_ffmpeg': True,
        'postprocessor_args': [
            '-id3v2_version', '3',
        ]
    }

    try:
        print("\n--- Iniciando descarga ---")
        with yt_dlp.YoutubeDL(opciones) as ydl:
            ydl.download([url])
        print("--- Descarga finalizada ---\n")
        messagebox.showinfo("Éxito", "MP3 descargado con imagen.")
    except Exception as e:
        print(f"Error: {e}")
        messagebox.showerror("Error", f"Ocurrió un problema:\n{e}")

# GUI
root = tk.Tk()
root.title("Descargador de MP3 de YouTube")
root.geometry("400x150")
root.resizable(False, False)

label = tk.Label(root, text="Pegá la URL de YouTube:")
label.pack(pady=10)

entry = tk.Entry(root, width=50)
entry.pack()

boton = tk.Button(root, text="Descargar MP3", command=descargar)
boton.pack(pady=20)

root.mainloop()
