import threading
import time
from typing import List, Dict, Tuple, Optional
from utils.logger import Logger

class FloatingText:
    """悬浮文字模块"""
    
    def __init__(self):
        self._name = "悬浮文字"
        self._description = "在游戏屏幕上显示自定义悬浮文字"
        self._is_enabled = True
        
        self.logger = Logger(self._name)
        self.text_elements = []
        self.render_thread = None
        self.should_render = False
        
        self.logger.info(f"模块 {self._name} 已创建")
        
    @property
    def name(self) -> str:
        return self._name
        
    @property
    def description(self) -> str:
        return self._description
        
    @property
    def is_enabled(self) -> bool:
        return self._is_enabled
        
    @is_enabled.setter
    def is_enabled(self, value: bool):
        self._is_enabled = value
        if not value:
            self.stop()
        
    def start(self):
        """启动模块"""
        if not self._is_enabled:
            self.logger.warning("模块未启用，跳过启动")
            return
        
        self.logger.info("启动悬浮文字模块...")
        
        # 启动渲染线程
        self.should_render = True
        self.render_thread = threading.Thread(target=self.render_loop, name="FloatingTextRenderThread")
        self.render_thread.daemon = True
        self.render_thread.start()
        
        self.logger.info("悬浮文字模块启动完成")
        
    def stop(self):
        """停止模块"""
        self.logger.info("停止悬浮文字模块...")
        
        self.should_render = False
        if self.render_thread and self.render_thread.is_alive():
            self.render_thread.join(timeout=1.0)
        
        self.clear_all_text()
        
        self.logger.info("悬浮文字模块已停止")
        
    def add_text(self, content: str, position: Tuple[float, float] = (0, 0), 
                 color: Tuple[int, int, int] = (255, 255, 255), duration: Optional[float] = None):
        """添加悬浮文字
        
        Args:
            content: 文字内容
            position: (x, y) 坐标
            color: (r, g, b) 颜色
            duration: 显示时长（秒），None表示永久显示
        """
        text_id = len(self.text_elements)
        text_element = {
            'id': text_id,
            'content': content,
            'position': position,
            'color': color,
            'created_at': time.time(),
            'duration': duration,
            'visible': True
        }
        
        self.text_elements.append(text_element)
        self.logger.debug(f"添加悬浮文字: {content}")
        
        return text_id
        
    def remove_text(self, text_id: int) -> bool:
        """移除指定文字"""
        for i, text in enumerate(self.text_elements):
            if text['id'] == text_id:
                self.text_elements.pop(i)
                self.logger.debug(f"移除悬浮文字: {text_id}")
                return True
        return False
        
    def clear_all_text(self):
        """清除所有文字"""
        self.text_elements.clear()
        self.logger.debug("清除所有悬浮文字")
        
    def render_loop(self):
        """渲染循环"""
        self.logger.info("渲染线程启动")
        
        while self.should_render:
            try:
                self.render_frame()
                time.sleep(0.016)  # 约60 FPS
            except Exception as e:
                self.logger.error(f"渲染错误: {e}")
                time.sleep(0.1)
                
        self.logger.info("渲染线程停止")
        
    def render_frame(self):
        """渲染单帧"""
        # TODO: 实际渲染逻辑，这里只是模拟
        current_time = time.time()
        
        # 移除过期的文字
        self.text_elements[:] = [text for text in self.text_elements 
                                 if text['duration'] is None or 
                                 (current_time - text['created_at']) < text['duration']]
        
        # 渲染每个文字元素
        for text in self.text_elements:
            if text['visible']:
                # 模拟渲染：打印到日志（实际应该渲染到游戏画面）
                # self.logger.debug(f"渲染文字: {text['content']} at {text['position']}")
                pass
                
    def get_all_text_elements(self) -> List[Dict]:
        """获取所有文字元素"""
        return self.text_elements.copy()
