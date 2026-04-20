# -*- coding: utf-8 -*-
"""
记事本UI组件模块
=================
本模块实现了记事本的所有用户界面组件，
包括菜单栏、文本区域、滚动条、状态栏等。

作者: 记事本开发团队
日期: 2026-04-20
"""

import tkinter as tk
from tkinter import ttk
from config import (
    FONT_FAMILY, FONT_SIZE, FONT_STYLE,
    TEXT_BG_COLOR, TEXT_FG_COLOR,
    SELECT_BG_COLOR, SELECT_FG_COLOR,
    INSERT_CURSOR_COLOR, INSERT_CURSOR_WIDTH,
    TEXT_WRAP, WINDOW_TITLE, DEFAULT_FILENAME,
    STATUS_BAR_BG, STATUS_BAR_HEIGHT
)


class MenuBar:
    """
    菜单栏类
    ========
    该类创建并管理记事本的菜单栏，包括：
    - 文件菜单（新建、打开、保存、另存为、退出）
    - 编辑菜单（撤销、重做、剪切、复制、粘贴、删除、全选）
    - 帮助菜单（关于）
    """

    def __init__(self, root_window, file_ops):
        """
        初始化菜单栏

        参数:
            root_window: Tkinter的主窗口对象（Tk）
            file_ops: FileOperations对象，用于调用文件操作方法
        """
        # 保存主窗口引用
        self.root = root_window
        
        # 保存文件操作对象引用
        self.file_ops = file_ops
        
        # 创建菜单栏对象，依附于主窗口
        self.menu_bar = tk.Menu(self.root)
        
        # 配置主窗口使用这个菜单栏
        self.root.config(menu=self.menu_bar)
        
        # 创建各个子菜单
        self.create_file_menu()
        self.create_edit_menu()
        self.create_help_menu()

    def create_file_menu(self):
        """
        创建文件菜单
        ==========
        文件菜单包含以下选项：
        - 新建 (Ctrl+N)
        - 打开 (Ctrl+O)
        - 保存 (Ctrl+S)
        - 另存为 (Ctrl+Shift+S)
        - 分隔线
        - 退出 (Alt+F4)
        """
        # 创建"文件"菜单，不显示虚线边框（tearoff=False）
        # tearoff=True 时菜单可以被"撕下"成为独立窗口
        self.file_menu = tk.Menu(self.menu_bar, tearoff=False)
        
        # 将"文件"菜单添加到菜单栏
        self.menu_bar.add_cascade(label="文件(F)", menu=self.file_menu, underline=3)
        
        # 添加菜单项：新建
        # label: 显示的文字
        # command: 点击时调用的方法
        # accelerator: 显示在菜单右侧的快捷键提示（注意：这只是显示，需要单独绑定事件）
        # underline: 下划线的字符索引（用于Alt快捷键）
        self.file_menu.add_command(
            label="新建(N)",
            command=self.file_ops.new_file,
            accelerator="Ctrl+N",
            underline=3
        )
        
        # 添加菜单项：打开
        self.file_menu.add_command(
            label="打开(O)",
            command=self.file_ops.open_file,
            accelerator="Ctrl+O",
            underline=3
        )
        
        # 添加菜单项：保存
        self.file_menu.add_command(
            label="保存(S)",
            command=self.file_ops.save_file,
            accelerator="Ctrl+S",
            underline=3
        )
        
        # 添加菜单项：另存为
        self.file_menu.add_command(
            label="另存为(A)",
            command=self.file_ops.save_as_file,
            accelerator="Ctrl+Shift+S",
            underline=4
        )
        
        # 添加分隔线
        self.file_menu.add_separator()
        
        # 添加菜单项：退出
        self.file_menu.add_command(
            label="退出(X)",
            command=self.file_ops.exit_app,
            accelerator="Alt+F4",
            underline=3
        )

    def create_edit_menu(self):
        """
        创建编辑菜单
        ==========
        编辑菜单包含以下选项：
        - 撤销 (Ctrl+Z)
        - 重做 (Ctrl+Y)
        - 分隔线
        - 剪切 (Ctrl+X)
        - 复制 (Ctrl+C)
        - 粘贴 (Ctrl+V)
        - 删除
        - 分隔线
        - 全选 (Ctrl+A)
        """
        # 创建"编辑"菜单
        self.edit_menu = tk.Menu(self.menu_bar, tearoff=False)
        
        # 将"编辑"菜单添加到菜单栏
        self.menu_bar.add_cascade(label="编辑(E)", menu=self.edit_menu, underline=3)
        
        # 添加菜单项：撤销
        # 使用lambda表达式调用text_widget的方法
        self.edit_menu.add_command(
            label="撤销(U)",
            command=lambda: self.file_ops.text_widget.event_generate("<<Undo>>"),
            accelerator="Ctrl+Z",
            underline=3
        )
        
        # 添加菜单项：重做
        self.edit_menu.add_command(
            label="重做(R)",
            command=lambda: self.file_ops.text_widget.event_generate("<<Redo>>"),
            accelerator="Ctrl+Y",
            underline=3
        )
        
        # 添加分隔线
        self.edit_menu.add_separator()
        
        # 添加菜单项：剪切
        self.edit_menu.add_command(
            label="剪切(T)",
            command=lambda: self.file_ops.text_widget.event_generate("<<Cut>>"),
            accelerator="Ctrl+X",
            underline=3
        )
        
        # 添加菜单项：复制
        self.edit_menu.add_command(
            label="复制(C)",
            command=lambda: self.file_ops.text_widget.event_generate("<<Copy>>"),
            accelerator="Ctrl+C",
            underline=3
        )
        
        # 添加菜单项：粘贴
        self.edit_menu.add_command(
            label="粘贴(P)",
            command=lambda: self.file_ops.text_widget.event_generate("<<Paste>>"),
            accelerator="Ctrl+V",
            underline=3
        )
        
        # 添加菜单项：删除
        self.edit_menu.add_command(
            label="删除(L)",
            command=lambda: self.file_ops.text_widget.delete(tk.SEL_FIRST, tk.SEL_LAST) if self.file_ops.text_widget.tag_ranges(tk.SEL) else None,
            accelerator="Del",
            underline=3
        )
        
        # 添加分隔线
        self.edit_menu.add_separator()
        
        # 添加菜单项：全选
        self.edit_menu.add_command(
            label="全选(A)",
            command=lambda: self.file_ops.text_widget.tag_add(tk.SEL, "1.0", tk.END),
            accelerator="Ctrl+A",
            underline=3
        )

    def create_help_menu(self):
        """
        创建帮助菜单
        ==========
        帮助菜单包含以下选项：
        - 关于记事本
        """
        # 创建"帮助"菜单
        self.help_menu = tk.Menu(self.menu_bar, tearoff=False)
        
        # 将"帮助"菜单添加到菜单栏
        self.menu_bar.add_cascade(label="帮助(H)", menu=self.help_menu, underline=3)
        
        # 添加菜单项：关于
        self.help_menu.add_command(
            label="关于记事本",
            command=self.show_about
        )

    def show_about(self):
        """
        显示关于对话框
        =============
        显示记事本的版本信息和说明。
        """
        from tkinter import messagebox
        
        messagebox.showinfo(
            title="关于记事本",
            message=f"简易记事本 v1.0\n\n"
                    f"一个基于 Python Tkinter 的简单文本编辑器。\n\n"
                    f"功能：\n"
                    f"- 新建、打开、保存文本文件\n"
                    f"- 撤销、重做、复制、粘贴等编辑功能\n"
                    f"- 支持 UTF-8 和 GBK 编码\n\n"
                    f"快捷键：\n"
                    f"Ctrl+N: 新建文件\n"
                    f"Ctrl+O: 打开文件\n"
                    f"Ctrl+S: 保存文件\n"
                    f"Ctrl+Shift+S: 另存为\n"
                    f"Ctrl+Z: 撤销\n"
                    f"Ctrl+Y: 重做\n"
                    f"Ctrl+X: 剪切\n"
                    f"Ctrl+C: 复制\n"
                    f"Ctrl+V: 粘贴\n"
                    f"Ctrl+A: 全选\n"
                    f"Alt+F4: 退出"
        )


class TextArea:
    """
    文本区域类
    ==========
    该类创建并管理记事本的主要文本编辑区域，包括：
    - 文本输入框（支持多行、换行）
    - 垂直滚动条
    - 水平滚动条（可选）
    """

    def __init__(self, root_window):
        """
        初始化文本区域

        参数:
            root_window: Tkinter的主窗口对象（Tk）
        """
        # 保存主窗口引用
        self.root = root_window
        
        # 创建一个框架来容纳文本区域和滚动条
        # 使用Frame可以更好地控制布局
        self.frame = tk.Frame(self.root)
        
        # 使用pack布局管理器，让框架占满整个窗口
        # fill=tk.BOTH 表示在水平和垂直方向都填充
        # expand=True 表示可以随窗口大小调整
        self.frame.pack(fill=tk.BOTH, expand=True)
        
        # 创建垂直滚动条
        # orient=tk.VERTICAL 表示垂直方向
        self.scrollbar_y = tk.Scrollbar(self.frame, orient=tk.VERTICAL)
        
        # 创建水平滚动条
        # orient=tk.HORIZONTAL 表示水平方向
        self.scrollbar_x = tk.Scrollbar(self.frame, orient=tk.HORIZONTAL)
        
        # 创建文本组件（Text widget）
        # 参数说明：
        # - master: 父组件（这里是frame）
        # - wrap: 换行模式，"word"表示按单词换行，"char"按字符，"none"不换行
        # - font: 字体设置，元组格式：(字体名, 大小, 样式)
        # - bg: 背景色
        # - fg: 前景色（文字颜色）
        # - selectbackground: 选中文本的背景色
        # - selectforeground: 选中文本的前景色
        # - insertbackground: 插入光标（光标）的颜色
        # - insertwidth: 插入光标的宽度（像素）
        # - undo: 是否启用撤销/重做功能，True表示启用
        # - yscrollcommand: 垂直滚动的回调，关联到滚动条的set方法
        # - xscrollcommand: 水平滚动的回调
        self.text_widget = tk.Text(
            master=self.frame,
            wrap=TEXT_WRAP,  # 按单词换行
            font=(FONT_FAMILY, FONT_SIZE, FONT_STYLE),
            bg=TEXT_BG_COLOR,
            fg=TEXT_FG_COLOR,
            selectbackground=SELECT_BG_COLOR,
            selectforeground=SELECT_FG_COLOR,
            insertbackground=INSERT_CURSOR_COLOR,
            insertwidth=INSERT_CURSOR_WIDTH,
            undo=True,  # 启用撤销功能
            yscrollcommand=self.scrollbar_y.set,  # 垂直滚动关联
            xscrollcommand=self.scrollbar_x.set  # 水平滚动关联
        )
        
        # 配置垂直滚动条，使其控制文本区域的垂直滚动
        # command参数指定滚动条拖动时调用的方法
        self.scrollbar_y.config(command=self.text_widget.yview)
        
        # 配置水平滚动条，使其控制文本区域的水平滚动
        self.scrollbar_x.config(command=self.text_widget.xview)
        
        # 布局组件
        # 文本区域放在中间，占满空间
        self.text_widget.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        
        # 垂直滚动条放在右侧，只填充垂直方向
        self.scrollbar_y.pack(side=tk.RIGHT, fill=tk.Y)
        
        # 水平滚动条放在底部，只填充水平方向
        self.scrollbar_x.pack(side=tk.BOTTOM, fill=tk.X)


class StatusBar:
    """
    状态栏类
    ========
    该类创建并管理记事本底部的状态栏，
    用于显示当前状态信息，如光标位置、行数等。
    """

    def __init__(self, root_window, text_widget):
        """
        初始化状态栏

        参数:
            root_window: Tkinter的主窗口对象（Tk）
            text_widget: Text组件对象，用于获取光标位置
        """
        # 保存主窗口和文本组件引用
        self.root = root_window
        self.text_widget = text_widget
        
        # 创建状态栏标签
        # relief=tk.SUNKEN 表示凹陷效果
        # anchor=tk.W 表示左对齐
        # bd=1 表示边框宽度
        self.status_label = tk.Label(
            master=self.root,
            text="就绪",
            bg=STATUS_BAR_BG,
            fg="gray",
            font=("Microsoft YaHei", 9),
            relief=tk.SUNKEN,
            anchor=tk.W,
            bd=1
        )
        
        # 使用pack布局，放在窗口底部，填充水平方向
        self.status_label.pack(side=tk.BOTTOM, fill=tk.X)
        
        # 更新状态栏
        self.update_status()
        
        # 绑定事件，在光标移动或内容改变时更新状态栏
        # <<CursorMove>> 是虚拟事件，但可能不被支持
        # 使用 <KeyRelease> 和 <ButtonRelease-1> 来捕获大多数情况
        self.text_widget.bind("<KeyRelease>", self.update_status_event)
        self.text_widget.bind("<ButtonRelease-1>", self.update_status_event)

    def update_status(self):
        """
        更新状态栏显示
        ==============
        显示当前光标位置：行号 列号
        """
        try:
            # 获取当前光标位置
            # index(tk.INSERT) 返回光标位置的索引，格式为 "行号.列号"
            cursor_pos = self.text_widget.index(tk.INSERT)
            
            # 分割行号和列号
            line, column = cursor_pos.split(".")
            
            # 构建状态文本
            status_text = f"行: {line}  列: {int(column) + 1}"
            
            # 更新标签文本
            self.status_label.config(text=status_text)
            
        except:
            # 如果出错，显示"就绪"
            self.status_label.config(text="就绪")

    def update_status_event(self, event=None):
        """
        事件处理：更新状态栏
        ===================
        这个方法是为了接收event参数而设计的，
        实际工作委托给 update_status() 方法。
        """
        self.update_status()
