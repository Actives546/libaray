# -*- coding: utf-8 -*-
"""
记事本文件操作模块
===================
本模块实现了记事本的所有文件操作功能，
包括新建文件、打开文件、保存文件等。

作者: 记事本开发团队
日期: 2026-04-20
"""

import tkinter as tk
from tkinter import filedialog, messagebox
import os
from config import (
    FILE_TYPES, DEFAULT_FILE_TYPE, DEFAULT_FILENAME,
    UNSAVED_MARKER, UNSAVED_TITLE_FORMAT, SAVED_TITLE_FORMAT,
    WINDOW_TITLE
)


class FileOperations:
    """
    文件操作类
    ===========
    该类封装了所有与文件相关的操作，包括：
    - 新建文件（清空文本区域）
    - 打开文件（读取已有文件）
    - 保存文件（保存当前内容）
    - 另存为（另存为新文件）
    """

    def __init__(self, text_widget, root_window):
        """
        初始化文件操作对象

        参数:
            text_widget: Tkinter的文本组件对象（Text）
            root_window: Tkinter的主窗口对象（Tk）
        """
        # 保存文本组件的引用，用于读取和修改文本内容
        self.text_widget = text_widget
        
        # 保存主窗口的引用，用于更新窗口标题和定位对话框
        self.root_window = root_window
        
        # 当前打开的文件路径（如果是新建文件，则为None）
        self.current_file = None
        
        # 当前文件名（用于显示在窗口标题中）
        self.current_filename = DEFAULT_FILENAME
        
        # ==========================================
        # 未保存状态跟踪
        # ==========================================
        
        # 标记是否有未保存的修改
        # True: 有未保存的修改
        # False: 已保存或无修改
        self._is_modified = False
        
        # 保存原始内容的副本，用于比较是否有修改
        # 每次新建、打开、保存文件时更新此值
        self._original_content = ""
        
        # 标记是否是首次初始化（用于区分新建文件和实际修改）
        self._is_initialized = False

    def update_window_title(self):
        """
        更新窗口标题
        ============
        根据当前文件名和未保存状态更新窗口标题：
        - 有未保存修改："• 文件名 - 简易记事本"
        - 已保存："文件名 - 简易记事本"
        """
        # 从文件路径中提取文件名
        if self.current_file:
            self.current_filename = os.path.basename(self.current_file)
        
        # 根据是否有未保存的修改，选择不同的标题格式
        if self._is_modified:
            # 有未保存的修改，显示未保存标识
            title = UNSAVED_TITLE_FORMAT.format(
                marker=UNSAVED_MARKER,
                filename=self.current_filename,
                app_title=WINDOW_TITLE
            )
        else:
            # 已保存或无修改，显示普通标题
            title = SAVED_TITLE_FORMAT.format(
                filename=self.current_filename,
                app_title=WINDOW_TITLE
            )
        
        # 更新窗口标题
        self.root_window.title(title)

    def _get_current_content(self):
        """
        获取当前文本内容（内部方法）
        ==========================
        获取文本区域的内容，并去掉 Tkinter 自动添加的末尾换行符。
        
        返回值:
            处理后的文本内容字符串
        """
        # 获取所有文本内容
        content = self.text_widget.get("1.0", tk.END)
        
        # Tkinter 的 Text 组件会自动在末尾添加一个换行符
        # 我们需要去掉这个额外的换行符来获得准确的内容
        if content.endswith("\n"):
            content = content[:-1]
        
        return content

    def check_modified(self):
        """
        检查内容是否有修改
        =================
        比较当前内容和原始内容，判断是否有修改。
        这个方法会被频繁调用（每次文本改变时）。
        
        返回值:
            True: 有修改
            False: 无修改
        """
        # 获取当前内容
        current_content = self._get_current_content()
        
        # 比较当前内容和原始内容
        return current_content != self._original_content

    def mark_as_saved(self):
        """
        标记为已保存
        ============
        在保存文件后调用此方法：
        1. 更新原始内容为当前内容
        2. 将未保存状态标记为 False
        3. 更新窗口标题（去掉未保存标识）
        """
        # 更新原始内容为当前内容
        self._original_content = self._get_current_content()
        
        # 标记为已保存
        self._is_modified = False
        
        # 更新窗口标题（去掉未保存标识）
        self.update_window_title()

    def mark_as_modified(self):
        """
        标记为已修改
        ============
        在文本内容改变时调用此方法：
        1. 检查是否真的有修改（避免不必要的状态更新）
        2. 如果有修改，更新未保存状态
        3. 更新窗口标题（添加未保存标识）
        
        注意：此方法不会直接修改 _original_content，
              只有在保存时才会更新 _original_content。
        """
        # 检查是否真的有修改
        has_changed = self.check_modified()
        
        # 只有当状态发生变化时才更新（优化性能）
        if has_changed != self._is_modified:
            self._is_modified = has_changed
            self.update_window_title()

    def new_file(self, event=None):
        """
        新建文件
        ========
        清空当前文本区域，重置文件状态，
        准备开始编辑新文件。

        参数:
            event: 可选的事件对象（用于快捷键绑定）
        """
        # 清空文本区域（从第1行第0列到末尾）
        # Text组件的索引格式：行号.列号，行号从1开始，列号从0开始
        self.text_widget.delete("1.0", tk.END)
        
        # 重置当前文件路径为None
        self.current_file = None
        
        # 重置当前文件名为默认名称
        self.current_filename = DEFAULT_FILENAME
        
        # 标记为已保存（新建文件是空的，没有修改）
        self.mark_as_saved()
        
        # 返回"break"可以阻止事件继续传播（如果有的话）
        return "break"

    def open_file(self, event=None):
        """
        打开文件
        ========
        弹出文件选择对话框，让用户选择要打开的文件。
        支持.txt格式文件，读取文件内容并显示在文本区域。

        参数:
            event: 可选的事件对象（用于快捷键绑定）
        """
        # 弹出文件选择对话框
        # askopenfilename() 函数返回用户选择的文件完整路径
        # 如果用户取消选择，则返回空字符串
        file_path = filedialog.askopenfilename(
            # 父窗口，用于定位对话框位置
            parent=self.root_window,
            # 对话框标题
            title="打开文件",
            # 文件类型过滤器，控制对话框中显示哪些文件
            filetypes=FILE_TYPES,
            # 默认初始目录（可选，这里不设置，使用系统默认）
            # initialdir="",
            # 默认文件名（可选）
            # initialfile=""
        )
        
        # 检查用户是否选择了文件（点击了"打开"按钮）
        if file_path:
            try:
                # 打开文件并读取内容
                # mode='r' 表示只读模式
                # encoding='utf-8' 使用UTF-8编码读取，确保中文字符正常显示
                with open(file_path, mode='r', encoding='utf-8') as file:
                    content = file.read()
                
                # 清空当前文本区域
                self.text_widget.delete("1.0", tk.END)
                
                # 将读取的内容插入到文本区域
                # "1.0" 表示从第1行第0列开始插入
                self.text_widget.insert("1.0", content)
                
                # 更新当前文件路径
                self.current_file = file_path
                
                # 标记为已保存（刚打开的文件没有修改）
                self.mark_as_saved()
                
            except UnicodeDecodeError:
                # 如果文件不是UTF-8编码，尝试使用GBK编码
                try:
                    with open(file_path, mode='r', encoding='gbk') as file:
                        content = file.read()
                    
                    self.text_widget.delete("1.0", tk.END)
                    self.text_widget.insert("1.0", content)
                    self.current_file = file_path
                    
                    # 标记为已保存（刚打开的文件没有修改）
                    self.mark_as_saved()
                    
                except Exception as e:
                    # 如果两种编码都失败，显示错误消息
                    messagebox.showerror(
                        title="错误",
                        message=f"无法打开文件：{str(e)}\n\n请确保文件编码正确。"
                    )
                    
            except Exception as e:
                # 捕获其他异常并显示错误消息
                messagebox.showerror(
                    title="错误",
                    message=f"打开文件时发生错误：{str(e)}"
                )
        
        # 返回"break"阻止事件继续传播
        return "break"

    def save_file(self, event=None):
        """
        保存文件
        ========
        如果当前已有打开的文件，直接保存到原文件；
        如果是新建文件（未保存过），则弹出"另存为"对话框。

        参数:
            event: 可选的事件对象（用于快捷键绑定）
        """
        # 检查是否已有打开的文件路径
        if self.current_file:
            # 已有文件路径，直接保存到原文件
            try:
                # 获取文本区域的所有内容
                # "1.0" 表示从第1行第0列开始
                # tk.END 表示到文本末尾
                # get() 方法返回指定范围内的文本
                content = self.text_widget.get("1.0", tk.END)
                
                # 打开文件进行写入
                # mode='w' 表示写入模式（会覆盖原有内容）
                # encoding='utf-8' 使用UTF-8编码保存，兼容性好
                with open(self.current_file, mode='w', encoding='utf-8') as file:
                    file.write(content)
                
                # 标记为已保存
                self.mark_as_saved()
                    
            except Exception as e:
                # 捕获异常并显示错误消息
                messagebox.showerror(
                    title="错误",
                    message=f"保存文件时发生错误：{str(e)}"
                )
        else:
            # 没有已打开的文件路径，调用"另存为"
            self.save_as_file()
        
        # 返回"break"阻止事件继续传播
        return "break"

    def save_as_file(self, event=None):
        """
        另存为
        ======
        弹出保存文件对话框，让用户选择保存位置和文件名，
        将当前文本区域的内容保存为新文件。

        参数:
            event: 可选的事件对象（用于快捷键绑定）
        """
        # 弹出保存文件对话框
        # asksaveasfilename() 函数返回用户选择的保存路径
        # 如果用户取消选择，则返回空字符串
        file_path = filedialog.asksaveasfilename(
            # 父窗口
            parent=self.root_window,
            # 对话框标题
            title="保存文件",
            # 文件类型过滤器
            filetypes=FILE_TYPES,
            # 默认文件名（如果已保存过，使用当前文件名；否则使用默认名称）
            initialfile=self.current_filename,
            # 默认扩展名（如果用户没有输入扩展名，自动添加）
            defaultextension=DEFAULT_FILE_TYPE
        )
        
        # 检查用户是否选择了保存位置（点击了"保存"按钮）
        if file_path:
            try:
                # 获取文本区域的所有内容
                content = self.text_widget.get("1.0", tk.END)
                
                # 打开文件进行写入
                with open(file_path, mode='w', encoding='utf-8') as file:
                    file.write(content)
                
                # 更新当前文件路径
                self.current_file = file_path
                
                # 标记为已保存
                self.mark_as_saved()
                
            except Exception as e:
                # 捕获异常并显示错误消息
                messagebox.showerror(
                    title="错误",
                    message=f"保存文件时发生错误：{str(e)}"
                )
        
        # 返回"break"阻止事件继续传播
        return "break"

    def exit_app(self, event=None):
        """
        退出应用
        ========
        关闭记事本窗口，无需弹窗确认。

        参数:
            event: 可选的事件对象（用于快捷键绑定）
        """
        # 直接销毁主窗口，退出应用
        # destroy() 方法会关闭窗口并终止Tkinter主循环
        self.root_window.destroy()
        
        # 返回"break"阻止事件继续传播
        return "break"
