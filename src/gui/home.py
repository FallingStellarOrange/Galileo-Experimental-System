"""
Galileo Experimental System - Home / Main Window.
伽利略实验系统 - 主页
"""

from tool import SpecialStructure

from maliang import Tk, Canvas
from PIL.ImageTk import PhotoImage
"""
maliang
> Tk - 主窗口类
"""

class Home:
    def __init__(self, 
                 size: tuple[int, int] = [1280,720],
                 title: str = "伽利略实验系统 Galileo Experimental System",
                 icon: PhotoImage | None = None
                 ) -> None:
        # 创建主窗口
        self.root = Tk(size=size, title=title)
        
        # 加载图标并设置
        if icon is None:
            icon = SpecialStructure.icon_processing()
        self.root.iconphoto(True, icon)

        # 禁止调整窗口大小
        self.root.resizable(False, False)

        # 创建背景画布
        self.canvas_bg = Canvas(self.root, width=size[0], height=size[1])
        self.canvas_bg.pack(fill="both", expand=True)

        # 加载背景
        self.bg_photo = SpecialStructure.background_processing(size=size)

        if self.bg_photo:
            # 有背景图
            self.canvas_bg.create_image(0, 0, anchor="nw", image=self.bg_photo)
        else:
            # 纯色背景
            self.canvas_bg.create_rectangle(0, 0, size[0], size[1], fill="#f0f0f0", outline="")

    # 启动窗口 
    def run(self) -> None:
        self.root.mainloop()

if __name__ == "__main__":
    root = Home()
    root.run()