import threading
import time
from typing import List, Type, Optional
from utils.logger import Logger

class PluginCore:
    """插件核心，管理插件生命周期和模块"""
    
    _instance = None
    
    @classmethod
    def get_instance(cls):
        """获取单例实例"""
        if cls._instance is None:
            cls._instance = PluginCore()
        return cls._instance
    
    def __init__(self):
        self.logger = Logger("PluginCore")
        self.modules = []
        self.is_running = False
        self.is_initialized = False
        
        # UI实例（如果有）
        self.ui = None
        
        self.logger.info("PluginCore 实例已创建")
        
    def initialize(self):
        """初始化插件"""
        if self.is_initialized:
            self.logger.warning("插件已初始化，跳过重复初始化")
            return
        
        self.logger.info("开始初始化插件...")
        
        # TODO: 加载配置
        # TODO: 初始化游戏钩子
        
        # 加载模块
        self.load_modules()
        
        # 初始化UI
        self.init_ui()
        
        self.is_initialized = True
        self.logger.info("插件初始化完成")
        
    def start(self):
        """启动插件"""
        if not self.is_initialized:
            raise RuntimeError("插件未初始化，请先调用 initialize()")
        
        if self.is_running:
            self.logger.warning("插件已在运行中")
            return
        
        self.logger.info("启动插件...")
        self.is_running = True
        
        # 启动所有模块
        for module in self.modules:
            try:
                module.start()
                self.logger.debug(f"模块 {module.name} 已启动")
            except Exception as e:
                self.logger.error(f"启动模块 {module.name} 失败: {e}")
        
        # 启动UI（如果有）
        if self.ui:
            self.ui.start()
        
        self.logger.info("插件启动完成")
        
    def stop(self):
        """停止插件"""
        if not self.is_running:
            return
        
        self.logger.info("停止插件...")
        self.is_running = False
        
        # 停止所有模块
        for module in self.modules:
            try:
                module.stop()
            except Exception as e:
                self.logger.error(f"停止模块 {module.name} 失败: {e}")
        
        # 停止UI（如果有）
        if self.ui:
            self.ui.stop()
        
        self.logger.info("插件已停止")
        
    def run(self):
        """运行插件主循环（如果是GUI，则启动事件循环）"""
        if self.ui:
            self.ui.run()  # 这将进入Tkinter主循环
        else:
            # 如果没有UI，则进入一个简单的循环，直到收到停止信号
            try:
                while self.is_running:
                    time.sleep(0.1)
            except KeyboardInterrupt:
                self.logger.info("收到中断信号，正在停止...")
                self.stop()
                
    def load_modules(self):
        """加载功能模块"""
        # TODO: 动态加载模块，这里暂时硬编码
        from features.floating_text import FloatingText
        from features.map_enhancer import MapEnhancer
        from features.game_speed import GameSpeed
        
        self.modules.append(FloatingText())
        self.modules.append(MapEnhancer())
        self.modules.append(GameSpeed())
        
        self.logger.info(f"已加载 {len(self.modules)} 个模块")
        
    def init_ui(self):
        """初始化UI"""
        try:
            from ui.main_window import MainWindow
            self.ui = MainWindow(self)
            self.logger.info("UI初始化完成")
        except Exception as e:
            self.logger.error(f"初始化UI失败: {e}")
            self.ui = None
            
    def get_module(self, module_class):
        """获取指定类型的模块"""
        for module in self.modules:
            if isinstance(module, module_class):
                return module
        return None

class IFeatureModule:
    """功能模块接口"""
    
    @property
    def name(self) -> str:
        """模块名称"""
        raise NotImplementedError
        
    @property
    def description(self) -> str:
        """模块描述"""
        raise NotImplementedError
        
    @property
    def is_enabled(self) -> bool:
        """是否启用"""
        raise NotImplementedError
        
    @is_enabled.setter
    def is_enabled(self, value: bool):
        """设置启用状态"""
        raise NotImplementedError
        
    def start(self):
        """启动模块"""
        raise NotImplementedError
        
    def stop(self):
        """停止模块"""
        raise NotImplementedError
