from kivy.app import App
from kivy.uix.label import Label
class StarkApp(App):
    def build(self):
        return Label(text='Stark Ecosystem Online')
if __name__ == '__main__':
    StarkApp().run()
