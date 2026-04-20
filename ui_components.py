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
    - 文本输入框（支持多行、自动换行）
    - 垂直滚动条（仅当文字超出窗口高度时显示）
    - 水平滚动条（仅当关闭自动换行且文字超出窗口宽度时显示）

    改进功能：
    1. 滚动条自动显示/隐藏：内容能显示时不显示滚动条，显示不开时才显示
    2. 自动换行：文字到达窗口边缘时自动换行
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
        
        # 配置frame的grid布局权重，使文本区域可以随窗口大小调整
        # weight=1 表示该行/列会随窗口大小调整
        self.frame.rowconfigure(0, weight=1)  # 第0行（文本区域行）权重为1
        self.frame.columnconfigure(0, weight=1)  # 第0列（文本区域列）权重为1
        
        # ==========================================
        # 创建滚动条（先创建，但先不显示）
        # ==========================================
        
        # 创建垂直滚动条
        # orient=tk.VERTICAL 表示垂直方向
        self.scrollbar_y = tk.Scrollbar(self.frame, orient=tk.VERTICAL)
        
        # 创建水平滚动条
        # orient=tk.HORIZONTAL 表示水平方向
        self.scrollbar_x = tk.Scrollbar(self.frame, orient=tk.HORIZONTAL)
        
        # 标记滚动条当前是否可见
        self._scrollbar_y_visible = False
        self._scrollbar_x_visible = False
        
        # ==========================================
        # 创建文本组件（Text widget）
        # ==========================================
        
        # 创建文本组件
        # 注意：这里不直接绑定 yscrollcommand 和 xscrollcommand 到 scrollbar.set
        # 而是绑定到我们自定义的方法，以便实现滚动条的自动显示/隐藏
        self.text_widget = tk.Text(
            master=self.frame,
            wrap=TEXT_WRAP,  # 从配置文件读取，"word"表示自动换行
            font=(FONT_FAMILY, FONT_SIZE, FONT_STYLE),
            bg=TEXT_BG_COLOR,
            fg=TEXT_FG_COLOR,
            selectbackground=SELECT_BG_COLOR,
            selectforeground=SELECT_FG_COLOR,
            insertbackground=INSERT_CURSOR_COLOR,
            insertwidth=INSERT_CURSOR_WIDTH,
            undo=True,  # 启用撤销功能
            yscrollcommand=self._on_vertical_scroll,  # 自定义垂直滚动回调
            xscrollcommand=self._on_horizontal_scroll  # 自定义水平滚动回调
        )
        
        # 配置垂直滚动条，使其控制文本区域的垂直滚动
        # command参数指定滚动条拖动时调用的方法
        self.scrollbar_y.config(command=self.text_widget.yview)
        
        # 配置水平滚动条，使其控制文本区域的水平滚动
        self.scrollbar_x.config(command=self.text_widget.xview)
        
        # ==========================================
        # 布局组件
        # ==========================================
        
        # 文本区域放在第0行第0列，占满空间
        # sticky="nsew" 表示向四个方向拉伸
        self.text_widget.grid(row=0, column=0, sticky="nsew")
        
        # 注意：滚动条先不显示，等待内容变化时自动决定是否显示
        # 我们会在 _on_vertical_scroll 和 _on_horizontal_scroll 方法中
        # 动态显示或隐藏滚动条
        
        # ==========================================
        # 绑定额外事件
        # ==========================================
        
        # 绑定窗口大小变化事件，用于重新检查是否需要滚动条
        self.frame.bind("<Configure>", self._on_configure)
        
        # 绑定文本修改事件，用于重新检查是否需要滚动条
        self.text_widget.bind("<<Modified>>", self._on_modified)

    def _on_vertical_scroll(self, first, last):
        """
        垂直滚动回调（内部方法）
        ======================
        当文本区域的垂直视图发生变化时，Tkinter 会调用此方法。
        
        参数:
            first: 当前可见内容的起始位置（0.0 到 1.0 之间的浮点数）
            last: 当前可见内容的结束位置（0.0 到 1.0 之间的浮点数）
        
        例如：
        - (0.0, 1.0): 所有内容都可见，不需要滚动条
        - (0.0, 0.5): 只显示了上半部分，需要滚动条
        """
        # 先更新滚动条的位置
        # 这是原来 scrollbar.set 做的事情
        self.scrollbar_y.set(first, last)
        
        # 转换为浮点数
        first = float(first)
        last = float(last)
        
        # 判断是否需要显示垂直滚动条
        # 如果 first == 0.0 且 last == 1.0，说明所有内容都可见，不需要滚动条
        # 否则，说明有内容超出可视区域，需要显示滚动条
        need_scrollbar = not (first == 0.0 and last == 1.0)
        
        # 只在状态改变时才更新显示（优化性能）
        if need_scrollbar != self._scrollbar_y_visible:
            self._scrollbar_y_visible = need_scrollbar
            
            if need_scrollbar:
                # 显示垂直滚动条
                self.scrollbar_y.grid(row=0, column=1, sticky="ns")
            else:
                # 隐藏垂直滚动条
                # grid_remove() 会记住 grid 配置，方便后续重新显示
                self.scrollbar_y.grid_remove()

    def _on_horizontal_scroll(self, first, last):
        """
        水平滚动回调（内部方法）
        ======================
        当文本区域的水平视图发生变化时，Tkinter 会调用此方法。
        
        注意：
        - 当 TEXT_WRAP = "word" 或 "char" 时，文本会自动换行
        - 所以水平滚动条通常只在 TEXT_WRAP = "none" 时才需要显示
        
        参数:
            first: 当前可见内容的起始位置（0.0 到 1.0 之间的浮点数）
            last: 当前可见内容的结束位置（0.0 到 1.0 之间的浮点数）
        """
        # 如果启用了自动换行，水平滚动条永远不需要显示
        if TEXT_WRAP in ("word", "char"):
            # 确保水平滚动条是隐藏的
            if self._scrollbar_x_visible:
                self.scrollbar_x.grid_remove()
                self._scrollbar_x_visible = False
            return
        
        # 只有当 TEXT_WRAP = "none" 时，才需要考虑水平滚动条
        
        # 先更新滚动条的位置
        self.scrollbar_x.set(first, last)
        
        # 转换为浮点数
        first = float(first)
        last = float(last)
        
        # 判断是否需要显示水平滚动条
        need_scrollbar = not (first == 0.0 and last == 1.0)
        
        # 只在状态改变时才更新显示
        if need_scrollbar != self._scrollbar_x_visible:
            self._scrollbar_x_visible = need_scrollbar
            
            if need_scrollbar:
                # 显示水平滚动条
                self.scrollbar_x.grid(row=1, column=0, sticky="ew")
            else:
                # 隐藏水平滚动条
                self.scrollbar_x.grid_remove()

    def _on_configure(self, event=None):
        """
        窗口大小变化回调（内部方法）
        ==========================
        当窗口大小改变时，可能需要重新检查是否需要滚动条。
        
        但是，Tkinter 的 Text 组件在窗口大小改变时，
        会自动调用 yscrollcommand 和 xscrollcommand，
        所以通常不需要额外处理。
        
        这个方法主要是为了完整性和调试目的。
        """
        # 强制更新滚动条状态
        # 调用 yview 和 xview 会触发 yscrollcommand 和 xscrollcommand
        self.text_widget.yview("moveto", 0)
        self.text_widget.xview("moveto", 0)

    def _on_modified(self, event=None):
        """
        文本修改回调（内部方法）
        ======================
        当文本内容被修改时触发。
        
        注意：<<Modified>> 事件在修改后会被设置，
        需要手动重置，否则不会再次触发。
        """
        # 重置 modified 标志，以便下次修改时能再次触发事件
        self.text_widget.edit_modified(False)
        
        # 文本内容改变后，可能需要重新检查滚动条
        # 但实际上，Text 组件在内容改变时会自动调用 yscrollcommand
        # 所以这里不需要额外处理


class StatusBar:
    """
    状态栏类
    ========
    该类创建并管理记事本底部的状态栏，
    用于显示当前状态信息，如光标位置、行数、字符数等。

    改进功能：
    1. 使用固定高度，确保窗口缩小时状态栏不会消失
    2. 增加字符统计功能（总行数、总字符数、选中字符数）
    3. 改进列数统计逻辑（处理长行情况）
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
        
        # 创建一个框架来容纳状态栏的各个部分
        # 使用Frame可以更好地控制布局，确保状态栏固定高度
        self.frame = tk.Frame(
            master=self.root,
            bg=STATUS_BAR_BG,
            height=STATUS_BAR_HEIGHT
        )
        
        # 禁止框架自动调整大小以适应子组件
        # 这样可以保持固定的高度
        self.frame.pack_propagate(False)
        
        # 使用pack布局，放在窗口底部，填充水平方向
        # 不设置expand，确保状态栏不会被压缩或拉伸
        self.frame.pack(side=tk.BOTTOM, fill=tk.X)
        
        # 配置框架的grid布局，创建3列用于显示不同的信息
        # 第0列：光标位置（行、列）
        # 第1列：文档统计（总行数、总字符数）
        # 第2列：选中统计（选中字符数）
        self.frame.columnconfigure(0, weight=0)  # 固定宽度
        self.frame.columnconfigure(1, weight=1)  # 可拉伸，居中显示
        self.frame.columnconfigure(2, weight=0)  # 固定宽度
        
        # ==========================================
        # 创建左侧标签：显示光标位置（行、列）
        # ==========================================
        self.pos_label = tk.Label(
            master=self.frame,
            text="行: 1  列: 1",
            bg=STATUS_BAR_BG,
            fg="#333333",  # 深灰色，比纯黑更柔和
            font=("Microsoft YaHei", 9),
            anchor=tk.W,  # 左对齐
            padx=10  # 左右内边距
        )
        self.pos_label.grid(row=0, column=0, sticky="w")
        
        # ==========================================
        # 创建中间标签：显示文档统计信息
        # ==========================================
        self.stats_label = tk.Label(
            master=self.frame,
            text="总行数: 1  |  总字符: 0",
            bg=STATUS_BAR_BG,
            fg="#333333",
            font=("Microsoft YaHei", 9),
            anchor=tk.CENTER  # 居中对齐
        )
        self.stats_label.grid(row=0, column=1, sticky="ew")
        
        # ==========================================
        # 创建右侧标签：显示选中文本统计
        # ==========================================
        self.select_label = tk.Label(
            master=self.frame,
            text="选中: 0 字符",
            bg=STATUS_BAR_BG,
            fg="#333333",
            font=("Microsoft YaHei", 9),
            anchor=tk.E,  # 右对齐
            padx=10  # 左右内边距
        )
        self.select_label.grid(row=0, column=2, sticky="e")
        
        # 创建分隔线（可选，增加视觉效果）
        self.separator = tk.Frame(
            master=self.frame,
            bg="#cccccc",  # 浅灰色分隔线
            height=1
        )
        self.separator.pack(side=tk.TOP, fill=tk.X)
        
        # 更新状态栏
        self.update_status()
        
        # 绑定事件，在光标移动或内容改变时更新状态栏
        # 使用 <KeyRelease> 捕获键盘输入
        self.text_widget.bind("<KeyRelease>", self.update_status_event)
        # 使用 <ButtonRelease-1> 捕获鼠标点击
        self.text_widget.bind("<ButtonRelease-1>", self.update_status_event)
        # 使用 <<Selection>> 捕获选中文本的变化
        self.text_widget.bind("<<Selection>>", self.update_status_event)
        # 使用 <MouseWheel> 捕获鼠标滚轮滚动
        self.text_widget.bind("<MouseWheel>", self.update_status_event)

    def get_visual_column(self):
        """
        获取光标所在的"视觉列号"
        =======================
        改进的列数统计逻辑：
        - Tkinter默认返回的是字节索引（每个中文字符占2个位置）
        - 这个方法计算实际的"视觉列号"（每个字符，无论中英文，都算1列）
        
        例如：
        - 文本 "abc" 中，光标在 'c' 后面
        - Tkinter返回的列号是 3
        - 视觉列号也是 3
        
        - 文本 "中文a" 中，光标在 'a' 后面
        - Tkinter返回的列号是 5（中=2, 文=2, a=1）
        - 视觉列号应该是 3（中=1, 文=1, a=1）

        返回值:
            视觉列号（从1开始计数）
        """
        try:
            # 获取当前光标位置，格式为 "行号.列号（Tkinter内部索引）"
            cursor_pos = self.text_widget.index(tk.INSERT)
            line, tk_column = cursor_pos.split(".")
            tk_column = int(tk_column)
            
            # 获取当前行的文本内容
            # line_start = f"{line}.0" 表示第line行第0列
            # line_end = f"{line}.end" 表示第line行末尾
            line_text = self.text_widget.get(f"{line}.0", f"{line}.end")
            
            # 计算视觉列号
            # 遍历文本，统计到光标位置之前的实际字符数
            visual_col = 0
            current_pos = 0  # 当前Tkinter内部位置
            
            for char in line_text:
                # 如果当前位置已经达到或超过光标位置，停止计算
                if current_pos >= tk_column:
                    break
                
                # 每个字符（无论中英文）都算1个视觉列
                visual_col += 1
                
                # 计算这个字符在Tkinter中占用的位置数
                # 中文字符在Tkinter Text组件中占用2个索引位置
                # 英文字符和数字占用1个索引位置
                # 注意：这是一个近似值，实际取决于具体字符编码
                if ord(char) > 127:  # 非ASCII字符（可能是中文）
                    current_pos += 2
                else:  # ASCII字符
                    current_pos += 1
            
            # 视觉列号从1开始计数
            return visual_col + 1 if visual_col > 0 else 1
            
        except Exception as e:
            # 出错时返回默认值1
            return 1

    def count_total_chars(self):
        """
        统计总字符数
        ============
        统计文档中的总字符数，不包括末尾的自动换行符。
        
        返回值:
            (总行数, 总字符数) 的元组
        """
        try:
            # 获取所有文本内容
            # "1.0" 表示第1行第0列，tk.END 表示文档末尾
            all_text = self.text_widget.get("1.0", tk.END)
            
            # Tkinter的Text组件会自动在末尾添加一个换行符
            # 我们需要去掉这个额外的换行符来获得准确的字符数
            if all_text.endswith("\n"):
                all_text = all_text[:-1]
            
            # 统计总行数
            # 如果文本为空，总行数是1（至少有一行）
            if not all_text:
                total_lines = 1
            else:
                total_lines = all_text.count("\n") + 1
            
            # 统计总字符数（包括换行符）
            total_chars = len(all_text)
            
            return (total_lines, total_chars)
            
        except Exception as e:
            return (1, 0)

    def count_selected_chars(self):
        """
        统计选中的字符数
        ===============
        统计当前选中文本的字符数和行数。
        
        返回值:
            (选中字符数, 选中行数) 的元组
            如果没有选中文本，返回 (0, 0)
        """
        try:
            # 检查是否有选中文本
            # tag_ranges(tk.SEL) 返回选中文本的起始和结束位置
            # 如果没有选中，返回空元组
            if self.text_widget.tag_ranges(tk.SEL):
                # 获取选中文本
                selected_text = self.text_widget.get(tk.SEL_FIRST, tk.SEL_LAST)
                
                # 统计选中字符数
                selected_chars = len(selected_text)
                
                # 统计选中行数
                if selected_text:
                    selected_lines = selected_text.count("\n") + 1
                else:
                    selected_lines = 0
                
                return (selected_chars, selected_lines)
            else:
                # 没有选中文本
                return (0, 0)
                
        except Exception as e:
            return (0, 0)

    def update_status(self):
        """
        更新状态栏显示
        ==============
        更新以下信息：
        1. 光标位置：行号、视觉列号
        2. 文档统计：总行数、总字符数
        3. 选中统计：选中字符数（如果有选中）
        """
        try:
            # ==========================================
            # 1. 更新光标位置信息
            # ==========================================
            # 获取当前光标位置的行号
            cursor_pos = self.text_widget.index(tk.INSERT)
            line, _ = cursor_pos.split(".")
            
            # 获取视觉列号（改进后的列数统计）
            visual_col = self.get_visual_column()
            
            # 更新位置标签
            pos_text = f"行: {line}  列: {visual_col}"
            self.pos_label.config(text=pos_text)
            
            # ==========================================
            # 2. 更新文档统计信息
            # ==========================================
            total_lines, total_chars = self.count_total_chars()
            
            # 更新统计标签
            stats_text = f"总行数: {total_lines}  |  总字符: {total_chars}"
            self.stats_label.config(text=stats_text)
            
            # ==========================================
            # 3. 更新选中统计信息
            # ==========================================
            selected_chars, selected_lines = self.count_selected_chars()
            
            if selected_chars > 0:
                # 有选中文本，显示选中信息
                if selected_lines > 1:
                    select_text = f"选中: {selected_chars} 字符 ({selected_lines} 行)"
                else:
                    select_text = f"选中: {selected_chars} 字符"
                # 选中时用蓝色高亮显示
                self.select_label.config(text=select_text, fg="#0078D7")
            else:
                # 没有选中文本
                select_text = "选中: 0 字符"
                self.select_label.config(text=select_text, fg="#333333")
            
        except Exception as e:
            # 如果出错，显示默认信息
            self.pos_label.config(text="行: 1  列: 1")
            self.stats_label.config(text="总行数: 1  |  总字符: 0")
            self.select_label.config(text="选中: 0 字符", fg="#333333")

    def update_status_event(self, event=None):
        """
        事件处理：更新状态栏
        ===================
        这个方法是为了接收event参数而设计的，
        实际工作委托给 update_status() 方法。
        """
        self.update_status()
