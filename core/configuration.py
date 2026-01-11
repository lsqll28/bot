import json
import os
from typing import Any, Dict
from utils.logger import Logger

class Configuration:
    """配置管理"""
    
    _instance = None
    
    @classmethod
    def get_instance(cls):
        if cls._instance is None:
            cls._instance = Configuration()
        return cls._instance
    
    def __init__(self, config_file: str = "config.json"):
        self.logger = Logger("Configuration")
        self.config_file = config_file
        self.config = {}
        
    def load(self):
        """加载配置"""
        if not os.path.exists(self.config_file):
            self.logger.warning(f"配置文件 {self.config_file} 不存在，使用默认配置")
            self.config = self.get_default_config()
            self.save()
            return
        
        try:
            with open(self.config_file, 'r', encoding='utf-8') as f:
                self.config = json.load(f)
            self.logger.info(f"配置已从 {self.config_file} 加载")
        except Exception as e:
            self.logger.error(f"加载配置失败: {e}")
            self.config = self.get_default_config()
            
    def save(self):
        """保存配置"""
        try:
            with open(self.config_file, 'w', encoding='utf-8') as f:
                json.dump(self.config, f, ensure_ascii=False, indent=2)
            self.logger.info(f"配置已保存到 {self.config_file}")
        except Exception as e:
            self.logger.error(f"保存配置失败: {e}")
            
    def get(self, key: str, default: Any = None) -> Any:
        """获取配置项"""
        keys = key.split('.')
        value = self.config
        for k in keys:
            if isinstance(value, dict) and k in value:
                value = value[k]
            else:
                return default
        return value
    
    def set(self, key: str, value: Any):
        """设置配置项"""
        keys = key.split('.')
        config = self.config
        for i, k in enumerate(keys[:-1]):
            if k not in config:
                config[k] = {}
            config = config[k]
        config[keys[-1]] = value
        
    def get_default_config(self) -> Dict:
        """获取默认配置"""
        return {
            "plugin": {
                "name": "Bot Plugin",
                "version": "0.5.0",
                "author": "点睛团队"
            },
            "features": {
                "floating_text": {
                    "enabled": True,
                    "font_size": 14,
                    "font_color": "#FFFFFF"
                },
                "map_enhancer": {
                    "enabled": True,
                    "show_markers": True
                },
                "game_speed": {
                    "enabled": True,
                    "default_speed": 1.0
                }
            },
            "hotkeys": {
                "toggle_ui": "F2",
                "toggle_floating_text": "F3"
            }
        }
