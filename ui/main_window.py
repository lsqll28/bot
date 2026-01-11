import tkinter as tk
from tkinter import ttk, messagebox
import threading
from utils.logger import Logger

class MainWindow:
    """主窗口"""
    
    def __init__(self, plugin_core):
        self.plugin_core = plugin_core
        self.logger = Logger("MainWindow")
        
        self.root = None
        self.is_running = False
        
        self.logger.info("主窗口实例已创建")
        
    def start(self):
        """启动UI"""
        self.logger.info("启动UI...")
        
        # 在单独的线程中创建Tkinter窗口
        self.ui_thread = threading.Thread(target=self.create_window, name="UIThread")
        self.ui_thread.daemon = True
        self.ui_thread.start()
        
        self.is_running = True
        
    def stop(self):
        """停止UI"""
        self.logger.info("停止UI...")
        
        self.is_running = False
        
        if self.root:
            try:
                self.root.quit()
                self.root.destroy()
            except:
                pass
                
        self.logger.info("UI已停止")
        
    def run(self):
        """运行UI主循环（在UI线程中调用）"""
        if self.root:
            self.root.mainloop()
            
    def create_window(self):
        """创建窗口"""
        self.root = tk.Tk()
        self.root.title("Bot Plugin v0.5.0")
        self.root.geometry("600x400")
        self.root.minsize(400, 300)
        
        # 设置窗口关闭行为
        self.root.protocol("WM_DELETE_WINDOW", self.on_closing)
        
        # 创建界面
        self.create_menu()
        self.create_tabs()
        
        self.logger.info("UI窗口创建完成")
        
        # 运行主循环
        self.run()
        
    def create_menu(self):
        """创建菜单栏"""
        menubar = tk.Menu(self.root)
        self.root.config(menu=menubar)
        
        # 文件菜单
        file_menu = tk.Menu(menubar, tearoff=0)
        file_menu.add_command(label="保存设置", command=self.on_save_settings)
        file_menu.add_command(label="加载设置", command=self.on_load_settings)
        file_menu.add_separator()
        file_menu.add_command(label="退出", command=self.on_exit)
        menubar.add_cascade(label="文件", menu=file_menu)
        
        # 视图菜单
        view_menu = tk.Menu(menubar, tearoff=0)
        view_menu.add_command(label="悬浮文字", command=self.show_floating_text_tab)
        view_menu.add_command(label="地图增强", command=self.show_map_enhancer_tab)
        view_menu.add_command(label="游戏加速", command=self.show_game_speed_tab)
        menubar.add_cascade(label="视图", menu=view_menu)
        
        # 帮助菜单
        help_menu = tk.Menu(menubar, tearoff=0)
        help_menu.add_command(label="关于", command=self.show_about)
        help_menu.add_command(label="文档", command=self.show_documentation)
        menubar.add_cascade(label="帮助", menu=help_menu)
        
    def create_tabs(self):
        """创建标签页"""
        tab_control = ttk.Notebook(self.root)
        
        # 概览标签
        overview_tab = ttk.Frame(tab_control)
        self.create_overview_tab(overview_tab)
        tab_control.add(overview_tab, text="概览")
        
        # 悬浮文字标签
        floating_text_tab = ttk.Frame(tab_control)
        self.create_floating_text_tab(floating_text_tab)
        tab_control.add(floating_text_tab, text="悬浮文字")
        
        # 地图增强标签
        map_enhancer_tab = ttk.Frame(tab_control)
        self.create_map_enhancer_tab(map_enhancer_tab)
        tab_control.add(map_enhancer_tab, text="地图增强")
        
        # 游戏加速标签
        game_speed_tab = ttk.Frame(tab_control)
        self.create_game_speed_tab(game_speed_tab)
        tab_control.add(game_speed_tab, text="游戏加速")
        
        # 设置标签
        settings_tab = ttk.Frame(tab_control)
        self.create_settings_tab(settings_tab)
        tab_control.add(settings_tab, text="设置")
        
        tab_control.pack(expand=1, fill="both")
        
    def create_overview_tab(self, parent):
        """创建概览标签页"""
        # 插件状态
        status_label = tk.Label(parent, text="插件状态: 运行中", font=("微软雅黑", 12, "bold"))
        status_label.pack(pady=10)
        
        # 模块列表
        modules_label = tk.Label(parent, text="已加载模块:", font=("微软雅黑", 10, "bold"))
        modules_label.pack(pady=10)
        
        # 创建模块列表框架
        modules_frame = tk.Frame(parent)
        modules_frame.pack(fill="both", expand=True, padx=20, pady=10)
        
        # 添加模块信息
        for module in self.plugin_core.modules:
            module_frame = tk.Frame(modules_frame, relief=tk.GROOVE, borderwidth=1)
            module_frame.pack(fill="x", pady=5)
            
            # 启用复选框
            var = tk.BooleanVar(value=module.is_enabled)
            checkbutton = tk.Checkbutton(module_frame, text=module.name, variable=var,
                                         command=lambda m=module, v=var: self.toggle_module(m, v))
            checkbutton.pack(side=tk.LEFT, padx=10, pady=5)
            
            # 模块描述
            desc_label = tk.Label(module_frame, text=module.description, fg="gray")
            desc_label.pack(side=tk.LEFT, padx=20, pady=5)
            
    def create_floating_text_tab(self, parent):
        """创建悬浮文字标签页"""
        label = tk.Label(parent, text="悬浮文字设置 (开发中)", font=("微软雅黑", 10))
        label.pack(pady=20)
        
        add_button = tk.Button(parent, text="添加文字", command=self.on_add_floating_text)
        add_button.pack(pady=10)
        
    def create_map_enhancer_tab(self, parent):
        """创建地图增强标签页"""
        label = tk.Label(parent, text="地图增强设置 (开发中)", font=("微软雅黑", 10))
        label.pack(pady=20)
        
        toggle_button = tk.Button(parent, text="显示/隐藏标记", command=self.on_toggle_markers)
        toggle_button.pack(pady=10)
        
    def create_game_speed_tab(self, parent):
        """创建游戏加速标签页"""
        label = tk.Label(parent, text="游戏速度控制 (开发中)", font=("微软雅黑", 10))
        label.pack(pady=20)
        
        # 速度滑动条
        speed_label = tk.Label(parent, text="速度: 100%")
        speed_label.pack(pady=10)
        
        speed_scale = tk.Scale(parent, from_=10, to=500, orient=tk.HORIZONTAL,
                               length=300, command=lambda v: self.on_speed_changed(v, speed_label))
        speed_scale.set(100)
        speed_scale.pack(pady=10)
        
    def create_settings_tab(self, parent):
        """创建设置标签页"""
        label = tk.Label(parent, text="插件设置 (开发中)", font=("微软雅黑", 10))
        label.pack(pady=20)
        
        # 快捷键设置
        hotkey_label = tk.Label(parent, text="快捷键设置:")
        hotkey_label.pack(pady=10)
        
        hotkey_entry = tk.Entry(parent, width=20)
        hotkey_entry.insert(0, "F2")
        hotkey_entry.pack(pady=5)
        
    def toggle_module(self, module, var):
        """切换模块启用状态"""
        module.is_enabled = var.get()
        self.logger.info(f"模块 {module.name} 状态: {'启用' if module.is_enabled else '禁用'}")
        
    def on_add_floating_text(self):
        """添加悬浮文字"""
        messagebox.showinfo("提示", "添加悬浮文字功能开发中...")
        
    def on_toggle_markers(self):
        """切换标记显示"""
        map_module = self.plugin_core.get_module(self.plugin_core.modules[1].__class__)
        if map_module:
            map_module.toggle_overlay()
            
    def on_speed_changed(self, value, label):
        """速度改变"""
        label.config(text=f"速度: {value}%")
        # TODO: 应用速度设置
        
    def on_save_settings(self):
        """保存设置"""
        messagebox.showinfo("提示", "保存设置功能开发中...")
        
    def on_load_settings(self):
        """加载设置"""
        messagebox.showinfo("提示", "加载设置功能开发中...")
        
    def on_exit(self):
        """退出"""
        self.on_closing()
        
    def on_closing(self):
        """窗口关闭事件"""
        self.logger.info("窗口关闭")
        self.root.withdraw()  # 隐藏窗口
        
    def show_floating_text_tab(self):
        """显示悬浮文字标签页"""
        # TODO: 实现标签页切换
        messagebox.showinfo("提示", "显示悬浮文字标签页功能开发中...")
        
    def show_map_enhancer_tab(self):
        """显示地图增强标签页"""
        messagebox.showinfo("提示", "显示地图增强标签页功能开发中...")
        
    def show_game_speed_tab(self):
        """显示游戏加速标签页"""
        messagebox.showinfo("提示", "显示游戏加速标签页功能开发中...")
        
    def show_about(self):
        """显示关于对话框"""
        messagebox.showinfo("关于", 
            "Bot Plugin v0.5.0\n\n"
            "一个为《爱氏物语》设计的增强插件\n"
            "开发团队: 点睛\n"
            "许可证: MIT\n\n"
            "这是一个半成品，欢迎贡献代码！")
        
    def show_documentation(self):
        """显示文档"""
        messagebox.showinfo("提示", "文档功能开发中...")
