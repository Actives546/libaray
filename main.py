# -*- coding: utf-8 -*-
"""
简易记事本主程序
================
这是一个基于 Python Tkinter 开发的简单文本编辑器。
程序采用模块化设计，分为配置模块、文件操作模块、UI组件模块和主程序。

项目结构：
    main.py           - 主程序入口
    config.py         - 配置模块（定义常量和设置）
    file_operations.py - 文件操作模块（新建、打开、保存等）
    ui_components.py  - UI组件模块（菜单栏、文本区域等）

功能特性：
    - 可编辑的文本区域，支持换行、输入任意文字
    - 菜单栏包含「文件」选项，下拉菜单有「新建」「打开」「保存」「退出」
    - 新建：清空当前文本区域，重新开始编辑
    - 打开：弹出文件选择窗口，可选择.txt格式文件，读取文件内容并显示
    - 保存：弹出保存窗口，可选择保存路径，将内容保存为.txt文件
    - 退出：关闭记事本窗口，无需弹窗确认
    - 支持快捷键：Ctrl+N(新建)、Ctrl+O(打开)、Ctrl+S(保存)等
    - 支持撤销/重做、复制/粘贴等编辑功能
    - 状态栏显示光标位置（行号、列号）

作者: 记事本开发团队
日期: 2026-04-20
"""

# ==========================================
# 导入必要的模块
# ==========================================

# 导入 Tkinter 库，用于创建GUI界面
# tkinter 是 Python 标准库中的GUI工具包，无需额外安装
import tkinter as tk

# 导入我们自己编写的模块
# 从 config 模块导入窗口配置相关的常量
from config import (
    WINDOW_TITLE, WINDOW_WIDTH, WINDOW_HEIGHT,
    MIN_WIDTH, MIN_HEIGHT, DEFAULT_FILENAME
)

# 从 file_operations 模块导入 FileOperations 类
# 这个类封装了所有文件操作功能
from file_operations import FileOperations

# 从 ui_components 模块导入各个UI组件类
# MenuBar: 菜单栏
# TextArea: 文本区域
# StatusBar: 状态栏
from ui_components import MenuBar, TextArea, StatusBar


# ==========================================
# 主应用类
# ==========================================

class NotepadApp:
    """
    记事本应用主类
    ==============
    这个类是整个记事本应用的核心，负责：
    1. 创建和配置主窗口
    2. 初始化各个功能模块（文件操作、UI组件）
    3. 绑定快捷键
    4. 启动应用主循环
    """

    def __init__(self):
        """
        初始化记事本应用
        ===============
        在构造函数中完成所有初始化工作：
        - 创建主窗口
        - 创建文本区域
        - 创建文件操作对象
        - 创建菜单栏
        - 创建状态栏
        - 绑定快捷键
        """
        # ==============================
        # 步骤1：创建主窗口
        # ==============================
        
        # 创建 Tkinter 主窗口对象
        # tk.Tk() 是 Tkinter 应用的基础，每个应用有且只有一个 Tk 对象
        self.root = tk.Tk()
        
        # 设置窗口标题
        # 格式："文件名 - 记事本名称"
        self.root.title(f"{DEFAULT_FILENAME} - {WINDOW_TITLE}")
        
        # 设置窗口大小
        # geometry() 方法的参数格式："宽x高+左上角x坐标+左上角y坐标"
        # 这里只设置宽高，不设置位置，让系统自动定位
        self.root.geometry(f"{WINDOW_WIDTH}x{WINDOW_HEIGHT}")
        
        # 设置窗口最小尺寸
        # minsize(最小宽度, 最小高度)
        # 防止用户将窗口缩得太小导致界面混乱
        self.root.minsize(width=MIN_WIDTH, height=MIN_HEIGHT)
        
        # ==============================
        # 步骤2：创建文本区域
        # ==============================
        
        # 创建 TextArea 对象，这是主要的文本编辑区域
        # TextArea 类在 ui_components.py 中定义
        # 传入主窗口作为父组件
        self.text_area = TextArea(root_window=self.root)
        
        # 获取 Text 组件的引用，方便后续操作
        # text_widget 是 Tkinter 的 Text 对象，可以直接调用其方法
        self.text_widget = self.text_area.text_widget
        
        # ==============================
        # 步骤3：创建文件操作对象
        # ==============================
        
        # 创建 FileOperations 对象，用于处理文件相关操作
        # FileOperations 类在 file_operations.py 中定义
        # 需要传入两个参数：
        #   - text_widget: Text组件对象，用于读取和修改文本内容
        #   - root_window: 主窗口对象，用于更新窗口标题
        self.file_ops = FileOperations(
            text_widget=self.text_widget,
            root_window=self.root
        )
        
        # ==============================
        # 步骤4：创建菜单栏
        # ==============================
        
        # 创建 MenuBar 对象，这是顶部的菜单栏
        # MenuBar 类在 ui_components.py 中定义
        # 需要传入两个参数：
        #   - root_window: 主窗口对象
        #   - file_ops: FileOperations对象，用于调用文件操作方法
        self.menu_bar = MenuBar(
            root_window=self.root,
            file_ops=self.file_ops
        )
        
        # ==============================
        # 步骤5：创建状态栏
        # ==============================
        
        # 创建 StatusBar 对象，这是底部的状态栏
        # StatusBar 类在 ui_components.py 中定义
        # 需要传入两个参数：
        #   - root_window: 主窗口对象
        #   - text_widget: Text组件对象，用于获取光标位置
        self.status_bar = StatusBar(
            root_window=self.root,
            text_widget=self.text_widget
        )
        
        # ==============================
        # 步骤6：绑定快捷键
        # ==============================
        
        # 绑定全局快捷键
        # bind() 方法用于绑定事件和处理函数
        # 第一个参数是事件描述字符串，格式为："<修饰符-键名>"
        # 第二个参数是事件发生时调用的函数
        # 常见修饰符：Control(或Ctrl)、Shift、Alt、Meta
        # 注意：不同操作系统的修饰符可能有差异
        
        # Ctrl+N: 新建文件
        # 绑定到 file_ops.new_file 方法
        self.root.bind("<Control-n>", self.file_ops.new_file)
        
        # Ctrl+O: 打开文件
        self.root.bind("<Control-o>", self.file_ops.open_file)
        
        # Ctrl+S: 保存文件
        self.root.bind("<Control-s>", self.file_ops.save_file)
        
        # Ctrl+Shift+S: 另存为
        # 注意：Shift修饰符会影响键名的大小写，S必须大写
        self.root.bind("<Control-Shift-S>", self.file_ops.save_as_file)
        
        # Ctrl+Shift+S 备用绑定（某些系统可能需要小写）
        self.root.bind("<Control-Shift-s>", self.file_ops.save_as_file)
        
        # Alt+F4: 退出应用（Windows系统标准退出快捷键）
        # 注意：这个快捷键在某些系统上可能由系统处理，
        # 这里我们也绑定一下，确保兼容性
        self.root.bind("<Alt-F4>", self.file_ops.exit_app)
        
        # ==============================
        # 步骤7：设置窗口关闭事件
        # ==============================
        
        # 绑定窗口关闭按钮（右上角的X）
        # protocol() 方法用于处理窗口管理器的协议
        # "WM_DELETE_WINDOW" 是用户点击关闭按钮时触发的协议
        # 我们将其绑定到 file_ops.exit_app 方法，确保一致的退出行为
        self.root.protocol("WM_DELETE_WINDOW", self.file_ops.exit_app)
        
        # ==============================
        # 步骤8：绑定文本修改事件（用于未保存状态标识）
        # ==============================
        
        # 绑定文本修改事件，用于更新未保存状态
        # 当文本内容改变时，检查是否有未保存的修改，并更新窗口标题
        
        # 绑定 <<Modified>> 事件（文本内容被修改时触发）
        self.text_widget.bind("<<Modified>>", self._on_text_modified)
        
        # 绑定键盘事件（按键释放时检查）
        self.text_widget.bind("<KeyRelease>", self._on_text_modified)
        
        # 绑定鼠标事件（粘贴等操作后检查）
        self.text_widget.bind("<ButtonRelease-1>", self._on_text_modified)
        
        # 初始化时标记为已保存（新建文件是空的，没有修改）
        self.file_ops.mark_as_saved()

    def _on_text_modified(self, event=None):
        """
        文本修改事件处理
        ===============
        当文本内容改变时调用此方法：
        1. 重置 <<Modified>> 事件标志（如果需要）
        2. 调用 file_ops.mark_as_modified() 检查是否有修改
        3. 更新窗口标题（添加/移除未保存标识）
        """
        # 检查是否是 <<Modified>> 事件
        # 如果是，需要手动重置 modified 标志，否则不会再次触发
        if event and event.type == "2":  # 2 表示 VirtualEvent
            self.text_widget.edit_modified(False)
        
        # 调用文件操作对象的 mark_as_modified 方法
        # 这个方法会检查内容是否真的有修改，并更新窗口标题
        self.file_ops.mark_as_modified()

    def run(self):
        """
        启动应用
        =======
        调用 Tkinter 的主循环方法，开始事件处理。
        mainloop() 会让程序进入等待状态，直到用户关闭窗口。
        """
        # 启动 Tkinter 主事件循环
        # 这个方法会一直运行，直到窗口被关闭
        # 在主循环中，Tkinter 会处理用户的各种操作（点击、键盘输入等）
        self.root.mainloop()


# ==========================================
# 程序入口
# ==========================================

# 这是Python的标准写法，用于判断当前脚本是被直接运行还是被导入
# 如果是直接运行（__name__ == "__main__"），则执行以下代码
# 如果是被其他脚本导入（__name__ 是模块名），则不执行

if __name__ == "__main__":
    """
    程序入口点
    =========
    当用户直接运行 python main.py 时，代码从这里开始执行。
    """
    
    # 打印欢迎信息
    print("=" * 50)
    print("欢迎使用简易记事本")
    print("=" * 50)
    print("正在启动应用...")
    print()
    print("快捷键说明：")
    print("  Ctrl+N    新建文件")
    print("  Ctrl+O    打开文件")
    print("  Ctrl+S    保存文件")
    print("  Ctrl+Shift+S  另存为")
    print("  Ctrl+Z    撤销")
    print("  Ctrl+Y    重做")
    print("  Ctrl+X    剪切")
    print("  Ctrl+C    复制")
    print("  Ctrl+V    粘贴")
    print("  Ctrl+A    全选")
    print("  Alt+F4    退出")
    print("=" * 50)
    print()
    
    # 创建应用实例
    # NotepadApp 是我们定义的主应用类
    app = NotepadApp()
    
    # 启动应用
    # run() 方法会调用 mainloop()，进入事件循环
    app.run()
    
    # 当用户关闭窗口后，mainloop() 返回，程序继续执行
    print("感谢使用，再见！")
