from kivy.config import Config
from kivy.utils import platform

if platform not in ("android", "ios"):
    Config.set("graphics", "width", "360")
    Config.set("graphics", "height", "640")
    Config.set("graphics", "resizable", "0")

from kivy.app import App
from kivy.uix.widget import Widget
from kivy.core.window import Window

class RocketRabbitGame(Widget):
    pass

class RocketRabbitApp(App):
    def build(self):
        return RocketRabbitGame()


if __name__ == '__main__':
    RocketRabbitApp().run()