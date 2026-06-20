import pygame
from constants import (
    PLAYER_RADIUS, 
    LINE_WIDTH, 
    PLAYER_TURN_SPEED, 
    PLAYER_SPEED, 
    PLAYER_SHOOT_SPEED,
    PLAYER_SHOOT_COOLDOWN_SECONDS
)
from circleshape import CircleShape
from shot import Shot

class Player(CircleShape):
    def __init__(self, x, y):
        super().__init__(x, y, PLAYER_RADIUS)
        self.rotation = 0
        self.shoot_timer = 0.0
        # البدء بسرعات متصفرة في المتجهات للتحكم بالاحتكاك
        self.velocity = pygame.Vector2(0, 0)

    def triangle(self) -> list[pygame.Vector2]:
        forward = pygame.Vector2(0, 1).rotate(self.rotation)
        right = pygame.Vector2(0, 1).rotate(self.rotation + 90) * self.radius / 1.5
        a = self.position + forward * self.radius
        b = self.position - forward * self.radius - right
        c = self.position - forward * self.radius + right
        return [a, b, c]

    def draw(self, screen):
        pygame.draw.polygon(screen, "white", self.triangle(), LINE_WIDTH)

    def rotate(self, dt):
        self.rotation += PLAYER_TURN_SPEED * dt

    # دالة الحركة المطورة: بتزود السرعة تدريجياً في اتجاه مقدمة السفينة
    def move(self, dt, direction_sign):
        forward = pygame.Vector2(0, 1).rotate(self.rotation)
        # إضافة تسارع تدريجي (Acceleration)
        self.velocity += forward * PLAYER_SPEED * dt * direction_sign

    def shoot(self):
        self.shoot_timer = PLAYER_SHOOT_COOLDOWN_SECONDS
        shot = Shot(self.position.x, self.position.y)
        direction = pygame.Vector2(0, 1).rotate(self.rotation)
        shot.velocity = direction * PLAYER_SHOOT_SPEED

    def update(self, dt: float) -> None:
        if self.shoot_timer > 0:
            self.shoot_timer -= dt

        keys = pygame.key.get_pressed()

        if keys[pygame.K_a]:
            self.rotate(-dt)
        if keys[pygame.K_d]:
            self.rotate(dt)
            
        if keys[pygame.K_w]:
            self.move(dt, 1) # للأمام
        if keys[pygame.K_s]:
            self.move(dt, -1) # للخلف

        # تطبيق حركة السفينة بناءً على سرعتها المتراكمة
        self.position += self.velocity * dt
        # إضافة احتكاك بسيط (Friction) عشان السفينة تقف بالتدريج لما تسيب الزرار
        self.velocity *= 0.98

        # تشغيل الالتفاف حول الشاشة للاعب
        self.wrap_around_screen()

        if keys[pygame.K_SPACE]:
            if self.shoot_timer <= 0:
                self.shoot_timer = 0.0
                self.shoot()