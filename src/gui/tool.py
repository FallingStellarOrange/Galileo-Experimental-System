from os import path as op
from PIL import Image, ImageTk
"""
PIL
> Image, ImageTk - 图像处理
os
> path - 路径处理
"""

# 路径处理方法类
class PathHandling:
    @staticmethod
    def base_dir_search() -> str:
        # 使用前提是与tool在同一目录下
        # 从当前文件位置推算项目根目录
        base_dir = op.dirname(op.dirname(op.dirname(op.abspath(__file__))))

        return base_dir

# 特殊结构处理方法类    
class SpecialStructure:
    # 实例化图标
    @staticmethod
    def icon_processing(path: str = None) -> ImageTk.PhotoImage:
        if path is None:
            path = r"assets/img/ico/galileo_400x400.png"

        # 如果是相对路径（相对于根目录），拼接项目根目录
        if not op.isabs(path):
            path = op.join(PathHandling.base_dir_search(), path)

        image = Image.open(path)
        return ImageTk.PhotoImage(image)
    
    # 实例化背景
    @staticmethod
    def background_processing(path: str = None, size: tuple[int, int] = None) -> ImageTk.PhotoImage:
        if path is None:
            path = r"assets/img/bg/background_default.png"
        
        # 如果是相对路径（相对于根目录），拼接项目根目录
        if not op.isabs(path):
            path = op.join(PathHandling.base_dir_search(), path)
        
        try:
            image = Image.open(path)

            if size:
                image = image.resize(size, Image.Resampling.LANCZOS)
            
            return ImageTk.PhotoImage(image)
        except (FileNotFoundError, OSError):
            return None