import os
import subprocess
import tkinter as tk
from tkinter import filedialog, messagebox
import pyperclip

FFMPEG_PATH = r'C:\ffmpeg\ffmpeg-master-latest-win64-gpl\bin\ffmpeg.exe'

class FLACtoMP3Converter:
    def __init__(self, root):
        self.root = root
        self.root.title("FLAC 转换器")
        self.root.geometry("500x500")
        self.root.resizable(False, False)
        
        self.flac_path = ""
        self.save_dir = ""
        
        self.create_widgets()
    
    def create_widgets(self):
        title_label = tk.Label(self.root, text="选择输出格式:", font=("Arial", 12))
        title_label.pack(pady=10)
        
        format_frame = tk.Frame(self.root)
        format_frame.pack(pady=10)
        
        self.output_format = tk.StringVar(value="mp3")
        formats = [("MP3", "mp3"), ("WAV", "wav"), ("OGG", "ogg")]
        for text, value in formats:
            rb = tk.Radiobutton(format_frame, text=text, variable=self.output_format, value=value, font=("Arial", 10))
            rb.pack(side=tk.LEFT, padx=10)
        
        select_flac_btn = tk.Button(self.root, text="选择FLAC文件", command=self.select_flac_file, width=20, height=2)
        select_flac_btn.pack(pady=15)
        
        self.flac_label = tk.Label(self.root, text="未选择文件", wraplength=350)
        self.flac_label.pack(pady=5)
        
        select_save_btn = tk.Button(self.root, text="选择保存目录", command=self.select_save_directory, width=20, height=2)
        select_save_btn.pack(pady=15)
        
        self.save_label = tk.Label(self.root, text="未选择目录", wraplength=350)
        self.save_label.pack(pady=5)
        
        convert_btn = tk.Button(self.root, text="开始转换", command=self.convert, width=20, height=2, bg="#4CAF50", fg="white")
        convert_btn.pack(pady=20)
    
    def select_flac_file(self):
        file_path = filedialog.askopenfilename(
            title="选择FLAC文件",
            filetypes=[("FLAC文件", "*.flac"), ("所有文件", "*.*")]
        )
        if file_path:
            self.flac_path = file_path
            self.flac_label.config(text=f"已选择: {os.path.basename(file_path)}")
            self.save_dir = os.path.dirname(file_path)
            self.save_label.config(text=f"已选择: {self.save_dir}")
    
    def select_save_directory(self):
        directory = filedialog.askdirectory(title="选择保存目录")
        if directory:
            self.save_dir = directory
            self.save_label.config(text=f"已选择: {directory}")
    
    def convert(self):
        if not self.flac_path:
            messagebox.showerror("错误", "请选择FLAC文件")
            return
        
        if not self.save_dir:
            messagebox.showerror("错误", "请选择保存目录")
            return
        
        try:
            base_name = os.path.splitext(os.path.basename(self.flac_path))[0]
            output_format = self.output_format.get()
            output_path = os.path.join(self.save_dir, f"{base_name}.{output_format}")
            
            cmd = [FFMPEG_PATH, "-i", self.flac_path, "-y"]
            
            if output_format == "mp3":
                cmd.extend(["-codec:a", "libmp3lame", "-b:a", "320k", output_path])
            elif output_format == "wav":
                cmd.extend(["-codec:a", "pcm_s16le", output_path])
            elif output_format == "ogg":
                cmd.extend(["-codec:a", "libvorbis", "-q:a", "6", output_path])
            
            result = subprocess.run(cmd, capture_output=True, text=True, encoding='utf-8', errors='replace')
            
            if result.returncode != 0:
                error_msg = result.stderr if result.stderr else result.stdout
                raise Exception(f"FFmpeg错误: {error_msg}")
            
            success_window = tk.Toplevel(self.root)
            success_window.title("成功")  # pyright: ignore[reportUnreachable, reportUnreachable, reportUnreachable]
            success_window.geometry("400x150")
            success_window.resizable(False, False)
            
            display_path = output_path.replace("/", "\\")
            info_label = tk.Label(success_window, text=f"转换完成！\n保存位置: {display_path}", padx=20, pady=10)
            info_label.pack()
            
            button_frame = tk.Frame(success_window)
            button_frame.pack(pady=10)
            
            open_folder_btn = tk.Button(button_frame, text="打开文件夹", width=10, command=lambda: os.startfile(os.path.dirname(output_path)))
            open_folder_btn.pack(side=tk.LEFT, padx=5)
            
            copy_btn = tk.Button(button_frame, text="复制", width=10, command=lambda: (pyperclip.copy(output_path), messagebox.showinfo("成功", "文件路径已复制到剪贴板")))
            copy_btn.pack(side=tk.LEFT, padx=5)
            
            close_btn = tk.Button(button_frame, text="关闭", width=10, command=success_window.destroy)
            close_btn.pack(side=tk.LEFT, padx=5)
            
            exit_btn = tk.Button(button_frame, text="退出", width=10, command=self.root.destroy)
            exit_btn.pack(side=tk.LEFT, padx=5)
        except Exception as e:
            error_msg = str(e)
            messagebox.showerror("错误", f"转换失败: {error_msg}")


if __name__ == "__main__":
    root = tk.Tk()
    app = FLACtoMP3Converter(root)
    root.mainloop()