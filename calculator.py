# -*- coding: utf-8 -*-
"""
桌面计算器应用
使用 Python + Tkinter 开发
功能：数字键、加减乘除、小数点、等于、清空、退格
"""

import tkinter as tk
from tkinter import font


class Calculator:
    """计算器类"""
    
    def __init__(self, root):
        """
        初始化计算器
        参数:
            root: Tkinter 根窗口
        """
        self.root = root
        self.root.title("计算器")
        self.root.geometry("320x450")
        self.root.resizable(False, False)  # 禁止调整窗口大小
        
        # 计算器状态变量
        self.current_expression = ""  # 当前表达式
        self.last_result = None       # 上一次计算结果
        self.new_number = True        # 是否需要开始新数字
        self.last_operator = None     # 上一个运算符
        
        # 创建界面
        self._create_display()
        self._create_buttons()
        
        # 绑定键盘事件
        self._bind_keyboard()
    
    def _create_display(self):
        """创建显示区域"""
        # 显示框容器
        display_frame = tk.Frame(self.root, bg="#1a1a2e", padx=10, pady=10)
        display_frame.pack(fill=tk.X)
        
        # 自定义字体
        display_font = font.Font(family="Microsoft YaHei", size=24, weight="bold")
        
        # 表达式显示（上方小字体）
        self.expression_label = tk.Label(
            display_frame,
            text="",
            font=("Microsoft YaHei", 12),
            bg="#1a1a2e",
            fg="#888888",
            anchor="e",
            justify="right"
        )
        self.expression_label.pack(fill=tk.X)
        
        # 结果显示（下方大字体）
        self.display_var = tk.StringVar()
        self.display_var.set("0")
        
        self.display_label = tk.Label(
            display_frame,
            textvariable=self.display_var,
            font=display_font,
            bg="#1a1a2e",
            fg="white",
            anchor="e",
            justify="right"
        )
        self.display_label.pack(fill=tk.X)
    
    def _create_buttons(self):
        """创建按钮区域 - 标准计算器布局"""
        # 按钮容器
        button_frame = tk.Frame(self.root, bg="#16213e", padx=5, pady=5)
        button_frame.pack(fill=tk.BOTH, expand=True)
        
        # 配置网格布局权重
        for i in range(5):  # 5行
            button_frame.rowconfigure(i, weight=1)
        for i in range(4):  # 4列
            button_frame.columnconfigure(i, weight=1)
        
        # 按钮配置：(文本, 行, 列, 样式)
        # 样式: "special" (特殊功能), "operator" (运算符), "number" (数字), "equal" (等于)
        buttons = [
            # 第一行：清空、退格、取余、除法
            ("C",  0, 0, "special"),
            ("⌫", 0, 1, "special"),
            ("%", 0, 2, "operator"),
            ("÷", 0, 3, "operator"),
            # 第二行
            ("7", 1, 0, "number"),
            ("8", 1, 1, "number"),
            ("9", 1, 2, "number"),
            ("×", 1, 3, "operator"),
            # 第三行
            ("4", 2, 0, "number"),
            ("5", 2, 1, "number"),
            ("6", 2, 2, "number"),
            ("-", 2, 3, "operator"),
            # 第四行
            ("1", 3, 0, "number"),
            ("2", 3, 1, "number"),
            ("3", 3, 2, "number"),
            ("+", 3, 3, "operator"),
            # 第五行
            ("0", 4, 0, "number"),
            (".", 4, 1, "number"),
            ("=", 4, 2, "equal"),
        ]
        
        # 按钮样式配置
        button_styles = {
            "special": {
                "bg": "#e94560",
                "fg": "white",
                "activebackground": "#ff6b8a",
                "activeforeground": "white"
            },
            "operator": {
                "bg": "#0f3460",
                "fg": "#00d9ff",
                "activebackground": "#1a4a85",
                "activeforeground": "#00d9ff"
            },
            "number": {
                "bg": "#1a1a2e",
                "fg": "white",
                "activebackground": "#2d2d4a",
                "activeforeground": "white"
            },
            "equal": {
                "bg": "#00d9ff",
                "fg": "#1a1a2e",
                "activebackground": "#00b3cc",
                "activeforeground": "#1a1a2e"
            }
        }
        
        # 按钮字体
        button_font = font.Font(family="Microsoft YaHei", size=16, weight="bold")
        
        # 创建按钮
        for text, row, col, style in buttons:
            # 获取样式
            style_config = button_styles[style]
            
            # 特殊处理：等于按钮跨2列
            columnspan = 2 if text == "=" else 1
            
            # 创建按钮
            btn = tk.Button(
                button_frame,
                text=text,
                font=button_font,
                relief=tk.FLAT,
                cursor="hand2",
                **style_config
            )
            btn.grid(
                row=row,
                column=col,
                columnspan=columnspan,
                padx=3,
                pady=3,
                sticky="nsew"
            )
            
            # 绑定点击事件
            if text == "C":
                btn.config(command=self._clear)
            elif text == "⌫":
                btn.config(command=self._backspace)
            elif text == "=":
                btn.config(command=self._calculate)
            elif text in "÷×-+%":
                btn.config(command=lambda t=text: self._input_operator(t))
            else:
                btn.config(command=lambda t=text: self._input_number(t))
    
    def _bind_keyboard(self):
        """绑定键盘事件"""
        # 数字键
        for key in "0123456789.":
            self.root.bind(f"<Key-{key}>", lambda e, k=key: self._input_number(k))
        
        # 运算符
        self.root.bind("<Key-+>", lambda e: self._input_operator("+"))
        self.root.bind("<Key-->", lambda e: self._input_operator("-"))
        self.root.bind("<Key-*>", lambda e: self._input_operator("×"))
        self.root.bind("<Key-/>", lambda e: self._input_operator("÷"))
        self.root.bind("<Key-%>", lambda e: self._input_operator("%"))
        
        # 功能键
        self.root.bind("<Return>", lambda e: self._calculate())
        self.root.bind("<KP_Enter>", lambda e: self._calculate())
        self.root.bind("<BackSpace>", lambda e: self._backspace())
        self.root.bind("<Escape>", lambda e: self._clear())
        self.root.bind("<Delete>", lambda e: self._clear())
    
    def _input_number(self, num):
        """
        输入数字或小数点
        参数:
            num: 数字字符或小数点
        """
        current = self.display_var.get()
        
        # 如果是新数字开始
        if self.new_number:
            if num == ".":
                # 小数点作为第一个字符
                self.display_var.set("0.")
            else:
                self.display_var.set(num)
            self.new_number = False
        else:
            # 已在输入中
            if num == ".":
                # 检查是否已有小数点
                if "." not in current:
                    self.display_var.set(current + ".")
            else:
                # 数字，追加到后面
                # 检查是否超过最大显示长度
                if len(current.replace(".", "")) < 12:
                    if current == "0":
                        self.display_var.set(num)
                    else:
                        self.display_var.set(current + num)
    
    def _input_operator(self, operator):
        """
        输入运算符
        参数:
            operator: 运算符 (+, -, ×, ÷, %)
        """
        current = self._get_display_value()
        
        # 如果有上一个运算符，先计算
        if self.last_operator and not self.new_number:
            self._calculate(keep_operator=True)
        
        # 保存当前值和运算符
        self.last_result = current
        self.last_operator = operator
        self.new_number = True
        
        # 更新表达式显示
        self._update_expression(current, operator)
    
    def _update_expression(self, value, operator=None):
        """
        更新表达式显示
        参数:
            value: 数值
            operator: 运算符（可选）
        """
        # 格式化数值显示
        formatted = self._format_number(value)
        
        if operator:
            # 显示历史表达式
            if self.current_expression:
                self.current_expression = f"{self.current_expression} {formatted} {operator}"
            else:
                self.current_expression = f"{formatted} {operator}"
        else:
            self.current_expression = f"{formatted} ="
        
        self.expression_label.config(text=self.current_expression)
    
    def _get_display_value(self):
        """获取当前显示的数值"""
        current = self.display_var.get()
        try:
            if "." in current:
                return float(current)
            else:
                return int(current)
        except:
            return 0
    
    def _format_number(self, value):
        """
        格式化数字显示
        参数:
            value: 数值
        返回:
            格式化后的字符串
        """
        try:
            # 如果是整数
            if isinstance(value, int) or value == int(value):
                return str(int(value))
            else:
                # 限制小数位数，去除末尾的0
                formatted = f"{value:.10f}".rstrip("0").rstrip(".")
                return formatted
        except:
            return "0"
    
    def _calculate(self, keep_operator=False):
        """
        计算结果
        参数:
            keep_operator: 是否保留运算符状态（用于连续计算）
        """
        try:
            # 如果没有运算符，直接返回
            if self.last_operator is None:
                if not keep_operator:
                    self._update_expression(self._get_display_value())
                return
            
            current = self._get_display_value()
            
            # 根据运算符计算
            if self.last_operator == "+":
                result = self.last_result + current
            elif self.last_operator == "-":
                result = self.last_result - current
            elif self.last_operator == "×":
                result = self.last_result * current
            elif self.last_operator == "÷":
                if current == 0:
                    self._show_error("除数不能为零")
                    return
                result = self.last_result / current
            elif self.last_operator == "%":
                result = self.last_result % current
            else:
                return
            
            # 显示结果
            self._display_result(result)
            
            # 重置状态
            if keep_operator:
                self.last_result = result
                self.new_number = True
            else:
                self._update_expression(result)
                self.last_operator = None
                self.current_expression = ""
                self.new_number = True
                
        except Exception as e:
            self._show_error("计算错误")
    
    def _display_result(self, result):
        """
        显示计算结果
        参数:
            result: 计算结果
        """
        formatted = self._format_number(result)
        
        # 检查结果长度
        if len(formatted) > 12:
            # 科学计数法
            self.display_var.set(f"{result:.6e}")
        else:
            self.display_var.set(formatted)
    
    def _show_error(self, message):
        """
        显示错误信息
        参数:
            message: 错误信息
        """
        self.display_var.set("Error")
        self.expression_label.config(text=message)
        self.last_operator = None
        self.current_expression = ""
        self.new_number = True
    
    def _clear(self):
        """清空所有数据"""
        self.current_expression = ""
        self.last_result = None
        self.last_operator = None
        self.new_number = True
        self.display_var.set("0")
        self.expression_label.config(text="")
    
    def _backspace(self):
        """退格删除"""
        if self.new_number:
            return
        
        current = self.display_var.get()
        
        if len(current) > 1:
            # 删除最后一个字符
            new_value = current[:-1]
            self.display_var.set(new_value)
        else:
            # 只剩一个字符，设为0
            self.display_var.set("0")
            self.new_number = True


def main():
    """主函数"""
    # 创建主窗口
    root = tk.Tk()
    
    # 设置窗口图标（如果有图标文件）
    try:
        root.iconbitmap(default="")
    except:
        pass
    
    # 创建计算器实例
    app = Calculator(root)
    
    # 主循环
    root.mainloop()


if __name__ == "__main__":
    main()
