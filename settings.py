class Settings:
    """存储游戏《外星人入侵》中所有设置的类"""
    def __init__(self):
        """初始化游戏的设置"""
        #屏幕设置
        self.screen_width = 1200
        self.screen_height = 800
        self.bg_color = (230,230,230)
        #飞船的设置
        self.ship_speed = 15.0
        self.ship_limit = 3
        #子弹设置
        self.bullet_speed = 8.0
        self.bullet_width = 3
        self.bullet_height = 15
        self.bullet_color = (60,60,60)
        self.bullets_allowed = 30
        #外星人设置
        self.alien_speed = 1.0
        self.fleet_drop_speed = 1.0
        #fleet_direction 为1表示向右移动，为-1表示向左移动
        self.fleet_direction = 1
        # 外星人得分
        self.alien_points = 50
