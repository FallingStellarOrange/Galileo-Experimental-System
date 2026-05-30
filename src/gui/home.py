"""
Galileo Experimental System - Home / Main Window.
伽利略实验系统 - 主页
"""

from tool import SpecialStructure

from maliang import Tk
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

    # 启动窗口 
    def run(self) -> None:
        self.root.mainloop()

if __name__ == "__main__":
    root = Home()
    root.run()