import pygame
from constants import LINE_WIDTH, SHOT_RADIUS
from circleshape import CircleShape

class Shot(CircleShape):
    def __init__(self, x: float, y: float) -> None:
        # استدعاء مشيد الأب وتمرير نصف قطر الطلقة الصغير
        super().__init__(x, y, SHOT_RADIUS)

    def draw(self, screen: pygame.Surface) -> None:
        # رسم الطلقة كدائرة بيضاء مفرغة صغيرة جداً
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)

    def update(self, dt: float) -> None:
        # تحريك الطلقة في خط مستقيم ثابت بناءً على سرعتها المتجهة
        self.position += self.velocity * dt