from kivymd.app import MDApp
from kivymd.uix.screenmanager import MDScreenManager
from kivymd.uix.screen import MDScreen
from kivy import platform
from kivy.core.window import Window
from kivy.metrics import dp
from kivymd.uix.widget import MDWidget
from kivy.clock import Clock
from random import randint


FPS = 60
BULLET_SPEED = dp(10)
PLAYER_SPEED = dp(5)
ENEMY_SPEED = dp(5)


class Bullet(MDWidget):
    ...


class Enemy(MDWidget):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.pos = (randint(0, int(Window.width-dp(60))), Window.height) 


class MainScreen(MDScreen):
    ...


class GameScreen(MDScreen):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        Clock.schedule_interval(self.update, 1/FPS)
        Clock.schedule_interval(self.spawn_enemy, 3)

        self.enemies = []
        self.lost = 0
        self.bullets = []
        self.eventkeys = {}   # {"left": True, "right": False, "fire": False}
    
    def spawn_enemy(self, dt):
        new_enemy = Enemy()
        self.enemies.append(new_enemy)
        self.ids.enemies_layout.add_widget(new_enemy)

    def update(self, dt):
        for key in self.eventkeys:
            if self.eventkeys[key] == True:
                if key == "left":
                    self.move_left()
                if key == "right":
                    self.move_right()
                if key == "fire":
                    self.fire()
                    self.eventkeys[key] = False
        # керування кулями
        for bullet in self.bullets:
            bullet.pos[1] += BULLET_SPEED
        # керування ворогами
        for enemy in self.enemies:
            enemy.y -= ENEMY_SPEED


    def press_key(self, key):
        self.eventkeys[key] = True

    def release_key(self, key):
        self.eventkeys[key] = False

    def move_left(self):
        self.ids.ship.pos[0] -= PLAYER_SPEED

    def move_right(self):
        self.ids.ship.pos[0] += PLAYER_SPEED 
    
    def fire(self):
        new_bullet = Bullet(pos = (self.ids.ship.center_x, self.ids.ship.top))
        self.bullets.append(new_bullet)
        self.ids.player_layout.add_widget(new_bullet)
    

class ShooterApp(MDApp):
    def build(self):
        self.sm = MDScreenManager()
        self.sm.add_widget(MainScreen(name="main"))
        self.sm.add_widget(GameScreen(name="game"))
        return self.sm


if platform != "android":
    Window.size = (400, 700)
    Window.top = 100
    Window.left = 600


app = ShooterApp()
app.run()