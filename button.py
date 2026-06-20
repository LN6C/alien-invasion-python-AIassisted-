import pygame

class Button:
    def __init__(self, ai_game, msg):
        """初始化按钮属性"""
        self.screen = ai_game.screen
        self.screen_rect = self.screen.get_rect()

        # 设置按钮的尺寸和其它属性
        self.width, self.height = 200, 50
        self.button_color = (0, 135, 0)
        self.text_color = (255, 255, 255)
        
        # 创建按钮的rect对象，并使其居中
        self.rect = pygame.Rect(0, 0, self.width, self.height)
        self.rect.center = self.screen_rect.center
        
        # 获取安全字体
        self.font = self._get_font(48)

        # 按钮的标签只需要创建一次
        self._prep_msg(msg)  # 修正了方法名

    def _get_font(self, size):
        """安全获取字体，处理系统字体初始化问题"""
        try:
            # 首先尝试常见字体
            return pygame.font.SysFont('Arial', size)
        except Exception:
            try:
                # 尝试获取默认字体
                return pygame.font.SysFont(pygame.font.get_default_font(), size)
            except Exception:
                # 最终回退到内置字体
                return pygame.font.Font(None, size)

    def _prep_msg(self, msg):  # 修正了方法名
        """将msg渲染成图像，并使其在按钮上居中"""
        self.msg_image = self.font.render(msg, True, self.text_color,
                                         self.button_color)
        self.msg_image_rect = self.msg_image.get_rect()
        self.msg_image_rect.center = self.rect.center

    def draw_button(self):
        """绘制一个用颜色填充的按钮，再绘制文本"""
        self.screen.fill(self.button_color, self.rect)
        self.screen.blit(self.msg_image, self.msg_image_rect)


