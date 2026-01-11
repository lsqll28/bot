
import json
import os
from typing import List, Dict, Tuple, Optional
from utils.logger import Logger

class MapEnhancer:
    """地图增强模块"""
    
    def __init__(self):
        self._name = "地图增强"
        self._description = "增强游戏地图功能，添加自定义标记和导航"
        self._is_enabled = True
        
        self.logger = Logger(self._name)
        self.markers = []
        self.is_overlay_visible = False
        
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
        
        self.logger.info("启动地图增强模块...")
        
        # 加载保存的标记
        self.load_markers()
        
        self.logger.info("地图增强模块启动完成")
        
    def stop(self):
        """停止模块"""
        self.logger.info("停止地图增强模块...")
        
        # 保存标记
        self.save_markers()
        
        self.logger.info("地图增强模块已停止")
        
    def add_marker(self, name: str, position: Tuple[float, float], 
                   marker_type: str = "custom", description: str = "") -> int:
        """添加地图标记
        
        Args:
            name: 标记名称
            position: (x, y) 坐标
            marker_type: 标记类型（quest, resource, enemy, npc, custom）
            description: 描述
        """
        marker = {
            'id': len(self.markers),
            'name': name,
            'position': position,
            'type': marker_type,
            'description': description,
            'visible': True
        }
        
        self.markers.append(marker)
        self.logger.info(f"添加地图标记: {name} ({marker_type}) 位置: {position}")
        
        return marker['id']
        
    def remove_marker(self, marker_id: int) -> bool:
        """移除地图标记"""
        for i, marker in enumerate(self.markers):
            if marker['id'] == marker_id:
                self.markers.pop(i)
                self.logger.debug(f"移除地图标记: {marker_id}")
                return True
        return False
        
    def toggle_overlay(self):
        """显示/隐藏地图覆盖层"""
        self.is_overlay_visible = not self.is_overlay_visible
        self.logger.info(f"地图覆盖层: {'显示' if self.is_overlay_visible else '隐藏'}")
        
    def calculate_path(self, start: Tuple[float, float], end: Tuple[float, float]) -> List[Tuple[float, float]]:
        """计算两点间路径（简化版）"""
        self.logger.debug(f"计算路径: {start} -> {end}")
        
        # TODO: 实现路径规划算法（如A*）
        # 目前返回直线路径
        return [start, end]
        
    def get_nearby_markers(self, position: Tuple[float, float], radius: float = 100) -> List[Dict]:
        """获取附近标记"""
        result = []
        for marker in self.markers:
            if marker['visible']:
                # 计算距离（简化版，假设坐标在同一坐标系）
                dist = ((marker['position'][0] - position[0]) ** 2 + 
                        (marker['position'][1] - position[1]) ** 2) ** 0.5
                if dist <= radius:
                    result.append(marker)
        return result
        
    def load_markers(self, file_path: str = "markers.json"):
        """加载标记"""
        if not os.path.exists(file_path):
            self.logger.warning(f"标记文件 {file_path} 不存在，跳过加载")
            return
        
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                self.markers = json.load(f)
            self.logger.info(f"已加载 {len(self.markers)} 个地图标记")
        except Exception as e:
            self.logger.error(f"加载标记失败: {e}")
            
    def save_markers(self, file_path: str = "markers.json"):
        """保存标记"""
        try:
            with open(file_path, 'w', encoding='utf-8') as f:
                json.dump(self.markers, f, ensure_ascii=False, indent=2)
            self.logger.info(f"已保存 {len(self.markers)} 个地图标记")
        except Exception as e:
            self.logger.error(f"保存标记失败: {e}")
            
    def get_all_markers(self) -> List[Dict]:
        """获取所有标记"""
        return self.markers.copy()
