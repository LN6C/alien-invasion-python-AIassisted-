import pygame.font

class Scoreboard:
    """显示得分信息的类"""

    def __init__(self, ai_game):
        """初始化显示得分涉及的属性"""
        self.screen = ai_game.screen
        self.screen_rect = self.screen.get_rect()
        self.settings = ai_game.settings
        self.stats = ai_game.stats
        self.ship = ai_game.ship
        self.aliens = ai_game.aliens

        # 显示得分信息时使用的字体设置
        self.text_color = (30, 30, 30)
        self.font = self._get_safe_font(36)  # 使用更安全的方法

        # 准备初始化各个图像
        self.prep_score()
        self.prep_ships()
        self.prep_aliens_left()

    def _get_safe_font(self, size):
        """完全安全获取字体的方法"""
        # 第一步：尝试使用预定义的字体名称
        known_safe_fonts = [
            "Arial", 
            "Helvetica", 
            "Tahoma", 
            "Verdana",
            "Courier New",
            "Times New Roman",
            "Microsoft YaHei",  # 微软雅黑（中文）
            "SimHei"            # 黑体（中文）
        ]

        for font_name in known_safe_fonts:
            try:
                return pygame.font.SysFont(font_name, size)
            except Exception:
                continue

        # 第二步：尝试获取系统默认字体
        try:
            default_font_name = pygame.font.get_default_font()
            if default_font_name:
                return pygame.font.SysFont(default_font_name, size)
        except Exception:
            pass

        # 第三步：如果都失败，则使用内置字体（绕过SysFont）
        try:
            # 在PyGame目录下查找内置字体
            for path in ["arial", "freesans", "univers"]:
                try:
                    font_path = pygame.font.match_font(path)
                    if font_path:
                        return pygame.font.Font(font_path, size)
                except Exception:
                    continue
        except Exception:
            pass

        # 最终回退：使用Font对象而不指定字体
        return pygame.font.Font(None, size)

    def prep_score(self):
        """将得分渲染为图像"""
        # 使用格式化的数字显示
        score_str = "Score: {:,}".format(self.stats.score)

        # 正确渲染图像
        self.score_image = self.font.render(score_str, True, 
                                          self.text_color, self.settings.bg_color)

        # 在屏幕右上角显示得分
        self.score_rect = self.score_image.get_rect()
        self.score_rect.right = self.screen_rect.right - 20
        self.score_rect.top = 20

    def prep_ships(self):
        """将飞船寿命渲染为图像"""
        ships_str = "Ships: {}".format(self.stats.ships_left)

        self.ships_image = self.font.render(ships_str, True,
                                          self.text_color, self.settings.bg_color)

        # 在屏幕左上角显示飞船寿命
        self.ships_rect = self.ships_image.get_rect()
        self.ships_rect.left = 20
        self.ships_rect.top = 20

    def prep_aliens_left(self):
        """将外星人剩余数量渲染为图像"""
        aliens_count = len(self.aliens)
        aliens_str = "Aliens: {}".format(aliens_count)

        self.aliens_image = self.font.render(aliens_str, True,
                                           self.text_color, self.settings.bg_color)

        # 在屏幕右上角（得分下方）显示外星人剩余数量
        self.aliens_rect = self.aliens_image.get_rect()
        self.aliens_rect.right = self.screen_rect.right - 20
        self.aliens_rect.top = self.score_rect.bottom + 10

    def show_score(self):
        """在屏幕上显示得分、飞船寿命和外星人数量"""
        self.screen.blit(self.score_image, self.score_rect)
        self.screen.blit(self.ships_image, self.ships_rect)
        self.screen.blit(self.aliens_image, self.aliens_rect)

    def update(self):
        """更新所有显示信息"""
        self.prep_score()
        self.prep_ships()
        self.prep_aliens_left()
