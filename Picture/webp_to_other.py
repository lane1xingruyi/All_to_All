import os
import tkinter as tk
from tkinter import filedialog, messagebox
from PIL import Image
import pyperclip

# SVG支持标志
SUPPORT_SVG = False

class WebPtoOtherConverter:
    def __init__(self, root):
        self.root = root
        self.root.title("WebP 转换器")
        self.root.geometry("500x500")
        self.root.resizable(False, False)
        
        self.webp_path = ""
        self.save_dir = ""
        self.output_format = tk.StringVar(value="jpg")
        self.ico_size = tk.StringVar(value="32x32")
        
        self.create_widgets()
    
    def create_widgets(self):
        # 格式选择标签
        format_label = tk.Label(self.root, text="选择输出格式:", font=("Arial", 12))
        format_label.pack(pady=10)
        
        # 格式单选项（水平排列）
        format_frame = tk.Frame(self.root)
        format_frame.pack(pady=10)
        
        formats = [("JPG", "jpg"), ("PNG", "png"), ("BMP", "bmp"), ("GIF", "gif"), ("SVG", "svg"), ("ICO", "ico")]
        for text, value in formats:
            rb = tk.Radiobutton(format_frame, text=text, variable=self.output_format, value=value, font=("Arial", 10), command=self.update_ico_size_ui)
            rb.pack(side=tk.LEFT, padx=10)
        
        # ICO大小选择（仅当选择ICO格式时显示）
        self.ico_size_frame = tk.Frame(self.root)
        self.ico_size_label = tk.Label(self.ico_size_frame, text="选择ICO大小:", font=("Arial", 12))
        self.ico_size_label.pack(pady=5)
        
        size_frame = tk.Frame(self.ico_size_frame)
        size_frame.pack(pady=5)
        
        sizes = ["16x16", "32x32", "48x48", "64x64", "256x256"]
        for size in sizes:
            rb = tk.Radiobutton(size_frame, text=size, variable=self.ico_size, value=size, font=("Arial", 10))
            rb.pack(side=tk.LEFT, padx=10)
        
        # 初始隐藏ICO大小选择
        self.ico_size_frame.pack_forget()
        
        # 选择WebP文件按钮
        select_webp_btn = tk.Button(self.root, text="选择WebP文件", command=self.select_webp_file, width=20, height=2)
        select_webp_btn.pack(pady=15)
        
        self.webp_label = tk.Label(self.root, text="未选择文件", wraplength=350)
        self.webp_label.pack(pady=5)
        
        # 选择保存目录按钮
        select_save_btn = tk.Button(self.root, text="选择保存目录", command=self.select_save_directory, width=20, height=2)
        select_save_btn.pack(pady=15)
        
        self.save_label = tk.Label(self.root, text="未选择目录", wraplength=350)
        self.save_label.pack(pady=5)
        
        # 转换按钮
        convert_btn = tk.Button(self.root, text="开始转换", command=self.convert, width=20, height=2, bg="#4CAF50", fg="white")
        convert_btn.pack(pady=20)
    
    def select_webp_file(self):
        file_path = filedialog.askopenfilename(
            title="选择WebP文件",
            filetypes=[("WebP文件", "*.webp"), ("所有文件", "*.*")]
        )
        if file_path:
            self.webp_path = file_path
            self.webp_label.config(text=f"已选择: {os.path.basename(file_path)}")
            self.save_dir = os.path.dirname(file_path)
            self.save_label.config(text=f"已选择: {self.save_dir}")
    
    def select_save_directory(self):
        directory = filedialog.askdirectory(title="选择保存目录")
        if directory:
            self.save_dir = directory
            self.save_label.config(text=f"已选择: {directory}")
    
    def update_ico_size_ui(self):
        """根据选择的输出格式显示或隐藏ICO大小选择界面"""
        if self.output_format.get() == "ico":
            self.ico_size_frame.pack(pady=10)
        else:
            self.ico_size_frame.pack_forget()
    
    def convert(self):
        if not self.webp_path:
            messagebox.showerror("错误", "请选择WebP文件")
            return
        
        if not self.save_dir:
            messagebox.showerror("错误", "请选择保存目录")
            return
        
        try:
            base_name = os.path.splitext(os.path.basename(self.webp_path))[0]
            output_format = self.output_format.get()
            output_path = os.path.join(self.save_dir, f"{base_name}.{output_format}")
            
            if output_format == "svg":
                # 创建简单的SVG文件，将图像数据嵌入为base64
                image = Image.open(self.webp_path)
                # 保存为临时PNG
                temp_png = os.path.join(self.save_dir, f"{base_name}_temp.png")
                image.save(temp_png, "PNG")
                
                # 读取PNG文件并转换为base64
                import base64
                with open(temp_png, "rb") as f:
                    png_data = base64.b64encode(f.read()).decode("utf-8")
                
                # 创建SVG内容
                svg_content = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{image.width}" height="{image.height}">
                    <image href="data:image/png;base64,{png_data}" width="{image.width}" height="{image.height}"/>
                </svg>'''
                
                # 写入SVG文件
                with open(output_path, "w", encoding="utf-8") as f:
                    f.write(svg_content)
                
                # 删除临时文件
                os.remove(temp_png)
            elif output_format == "ico":
                # 处理ICO格式
                image = Image.open(self.webp_path)
                
                # 获取选择的ICO大小
                size_str = self.ico_size.get()
                size = int(size_str.split("x")[0])
                
                # 将图片填充为正方形
                width, height = image.size
                max_dim = max(width, height)
                
                # 创建新的正方形图像，背景透明
                square_image = Image.new("RGBA", (max_dim, max_dim), (255, 255, 255, 0))
                
                # 计算居中位置
                left = (max_dim - width) // 2
                top = (max_dim - height) // 2
                
                # 粘贴原始图像到正方形中心
                square_image.paste(image, (left, top))
                
                # 调整到指定大小
                resized_image = square_image.resize((size, size), Image.LANCZOS)
                
                # 保存为ICO格式
                resized_image.save(output_path, "ICO")
            else:
                image = Image.open(self.webp_path)
                image.save(output_path, output_format.upper())
            
            # 创建自定义成功对话框
            success_window = tk.Toplevel(self.root)
            success_window.title("成功")
            success_window.geometry("400x150")
            success_window.resizable(False, False)
            
            # 成功信息
            display_path = output_path.replace("/", "\\")
            info_label = tk.Label(success_window, text=f"转换完成！\n保存位置: {display_path}", padx=20, pady=10)
            info_label.pack()
            
            # 按钮框架
            button_frame = tk.Frame(success_window)
            button_frame.pack(pady=10)
            
            # 打开文件夹按钮
            open_folder_btn = tk.Button(button_frame, text="打开文件夹", width=10, command=lambda: os.startfile(os.path.dirname(output_path)))
            open_folder_btn.pack(side=tk.LEFT, padx=5)
            
            # 复制按钮
            copy_btn = tk.Button(button_frame, text="复制", width=10, command=lambda: (pyperclip.copy(output_path), messagebox.showinfo("成功", "文件路径已复制到剪贴板")))
            copy_btn.pack(side=tk.LEFT, padx=5)
            
            # 关闭按钮
            close_btn = tk.Button(button_frame, text="关闭", width=10, command=success_window.destroy)
            close_btn.pack(side=tk.LEFT, padx=5)
            
            # 退出按钮
            exit_btn = tk.Button(button_frame, text="退出", width=10, command=self.root.destroy)
            exit_btn.pack(side=tk.LEFT, padx=5)
        except Exception as e:
            messagebox.showerror("错误", f"转换失败: {str(e)}")

if __name__ == "__main__":
    root = tk.Tk()
    app = WebPtoOtherConverter(root)
    root.mainloop()