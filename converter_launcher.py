import os
import tkinter as tk
from tkinter import messagebox
import subprocess
import sys

class ConverterLauncher:
    def __init__(self, root):
        self.root = root
        self.root.title("格式转换器")
        self.root.geometry("400x400")
        self.root.resizable(False, False)
        
        # 检查并安装依赖
        self.check_dependencies()
        
        self.create_widgets()
    
    def create_widgets(self):
        # 标题
        title_label = tk.Label(self.root, text="格式转换器", font=('Arial', 14, 'bold'))
        title_label.pack(pady=20)
        
        # 主按钮框架
        main_frame = tk.Frame(self.root)
        main_frame.pack(pady=10)
        
        # 转换器按钮列表
        converters = [
            ("图片转换器", self.show_image_converters),
            ("视屏转换器", lambda: messagebox.showinfo("提示", "视屏转换器功能开发中")),
            ("音频转换器", self.show_audio_converters),
            ("文档转换器", lambda: messagebox.showinfo("提示", "文档转换器功能开发中")),
            ("压缩转换器", lambda: messagebox.showinfo("提示", "压缩转换器功能开发中"))
        ]
        
        # 创建主转换器按钮
        for text, command in converters:
            btn = tk.Button(
                main_frame, 
                text=text, 
                width=30, 
                height=2, 
                font=('Arial', 11),
                command=command
            )
            btn.pack(pady=8, fill=tk.X)
        
        # 图片转换工具框架（初始隐藏）
        self.image_tools_frame = tk.Frame(self.root)
        
        # 图片转换工具列表
        image_converters = [
            ("BMP 转其他格式", "picture/bmp_to_other.py"),
            ("GIF 转其他格式", "picture/gif_to_other.py"),
            ("JPG 转其他格式", "picture/jpg_to_other.py"),
            ("PNG 转其他格式", "picture/png_to_other.py"),
            ("SVG 转其他格式", "picture/svg_to_other.py"),
            ("WebP 转其他格式", "picture/webp_to_other.py")
        ]
        
        # 创建图片转换工具按钮
        self.image_tool_buttons = []
        for text, script in image_converters:
            btn = tk.Button(
                self.image_tools_frame, 
                text=text, 
                width=30, 
                height=2, 
                command=lambda s=script: self.launch_converter(s)
            )
            btn.pack(pady=5, fill=tk.X)
            self.image_tool_buttons.append(btn)
    
    def show_image_converters(self):
        """显示图片转换工具"""
        # 创建一个新窗口显示图片转换工具
        image_window = tk.Toplevel(self.root)
        image_window.title("图片转换器")
        image_window.geometry("400x400")
        image_window.resizable(False, False)
        
        # 标题
        title_label = tk.Label(image_window, text="选择图片转换工具", font=('Arial', 12, 'bold'))
        title_label.pack(pady=15)
        
        # 工具框架
        tools_frame = tk.Frame(image_window)
        tools_frame.pack(pady=10)
        
        # 图片转换工具列表
        image_converters = [
            ("BMP 转其他格式", "picture/bmp_to_other.py"),
            ("GIF 转其他格式", "picture/gif_to_other.py"),
            ("JPG 转其他格式", "picture/jpg_to_other.py"),
            ("PNG 转其他格式", "picture/png_to_other.py"),
            ("SVG 转其他格式", "picture/svg_to_other.py"),
            ("WebP 转其他格式", "picture/webp_to_other.py")
        ]
        
        # 创建图片转换工具按钮
        for text, script in image_converters:
            btn = tk.Button(
                tools_frame, 
                text=text, 
                width=30, 
                height=2, 
                command=lambda s=script: self.launch_converter(s)
            )
            btn.pack(pady=5, fill=tk.X)
    
    def show_audio_converters(self):
        """显示音频转换工具"""
        # 创建一个新窗口显示音频转换工具
        audio_window = tk.Toplevel(self.root)
        audio_window.title("音频转换器")
        audio_window.geometry("400x400")
        audio_window.resizable(False, False)
        
        # 标题
        title_label = tk.Label(audio_window, text="选择音频转换工具", font=('Arial', 12, 'bold'))
        title_label.pack(pady=15)
        
        # 工具框架
        tools_frame = tk.Frame(audio_window)
        tools_frame.pack(pady=10)
        
        # 音频转换工具列表
        audio_converters = [
            ("FLAC 转其他格式", "Music/flac_to_other.py"),
            ("MP3 转其他格式", "Music/mp3_to_other.py"),
            ("WAV 转其他格式", "Music/wav_to_other.py"),
            ("OGG 转其他格式", "Music/ogg_to_other.py")
        ]
        
        # 创建音频转换工具按钮
        for text, script in audio_converters:
            btn = tk.Button(
                tools_frame, 
                text=text, 
                width=30, 
                height=2, 
                command=lambda s=script: self.launch_converter(s)
            )
            btn.pack(pady=5, fill=tk.X)
    
    def check_dependencies(self):
        """检查并安装必要的依赖"""
        dependencies = ["pyperclip", "Pillow"]
        
        for dep in dependencies:
            try:
                __import__(dep)
            except ImportError:
                try:
                    subprocess.check_call([sys.executable, "-m", "pip", "install", dep])
                except Exception as e:
                    messagebox.showerror("错误", f"安装依赖 {dep} 失败: {str(e)}")
    
    def launch_converter(self, script):
        """启动指定的转换工具"""
        script_path = os.path.join(os.path.dirname(__file__), script)
        if os.path.exists(script_path):
            try:
                # 使用sys.executable确保使用相同的Python解释器
                subprocess.Popen([sys.executable, script_path])
            except Exception as e:
                messagebox.showerror("错误", f"启动失败: {str(e)}")
        else:
            messagebox.showerror("错误", f"脚本不存在: {script}")

if __name__ == "__main__":
    root = tk.Tk()
    app = ConverterLauncher(root)
    root.mainloop()