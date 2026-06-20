class GameStats:

    def __init__(self,ai_game):
        """初始化统计信息"""
        self.settings = ai_game.settings
        self.reset_stats()

        # 添加游戏状态属性
        self.game_active = False  # 初始状态为未激活

    def reset_stats(self):
        """初始化在游戏运行期间可能发生变化的统计信息"""
        self.ships_left = self.settings.ship_limit
        self.score = 0
        self.aliens_killed = 0  # 记录击杀的外星人数量
