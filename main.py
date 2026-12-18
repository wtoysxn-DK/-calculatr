from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.gridlayout import GridLayout
from kivy.uix.button import Button
from kivy.uix.textinput import TextInput


class Calculator(BoxLayout):
    def __init__(self, **kwargs):
        super().__init__(orientation="vertical", **kwargs)
        self.screen = TextInput(
            readonly=True, halign="right", font_size=60,
            size_hint=(1, 0.2), multiline=False
        )
        self.add_widget(self.screen)

        grid = GridLayout(cols=4)
        keys = [
            "7", "8", "9", "/",
            "4", "5", "6", "*",
            "1", "2", "3", "-",
            "C", "0", "=", "+",
        ]
        for k in keys:
            grid.add_widget(Button(text=k, font_size=40, on_press=self.press))
        self.add_widget(grid)

    def press(self, button):
        t = button.text
        if t == "C":
            self.screen.text = ""
        elif t == "=":
            try:
                self.screen.text = str(eval(self.screen.text))
            except Exception:
                self.screen.text = "Error"
        else:
            self.screen.text += t


class CalcApp(App):
    def build(self):
        return Calculator()


CalcApp().run()
