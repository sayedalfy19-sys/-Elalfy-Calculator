
from kivy.app import App
from kivy.core.window import Window
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.gridlayout import GridLayout
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.metrics import dp

# =========================
# ANAS ALALFY
# EMERALD EDITION V3
# =========================

Window.clearcolor = (0.015, 0.045, 0.032, 1)

BG = (0.015, 0.045, 0.032, 1)
BUTTON = (0.07, 0.17, 0.12, 1)
GREEN = (0.06, 0.40, 0.26, 1)
EMERALD = (0.25, 0.90, 0.61, 1)
WHITE = (1, 1, 1, 1)


class AnasCalculator(App):

    def build(self):

        self.title = "ANAS ALALFY"

        self.first = None
        self.operator = None
        self.new_number = True

        main = BoxLayout(
            orientation="vertical",
            padding=dp(16),
            spacing=dp(12)
        )

        # HEADER

        header = BoxLayout(
            orientation="vertical",
            size_hint_y=None,
            height=dp(115)
        )

        header.add_widget(Label(
            text="ANAS ALALFY",
            font_size="29sp",
            bold=True,
            color=EMERALD
        ))

        header.add_widget(Label(
            text="PERSONAL CALCULATOR",
            font_size="15sp",
            color=WHITE
        ))

        header.add_widget(Label(
            text="EMERALD EDITION",
            font_size="13sp",
            color=EMERALD
        ))

        main.add_widget(header)

        # DISPLAY

        screen = BoxLayout(
            orientation="vertical",
            size_hint_y=None,
            height=dp(145),
            padding=dp(12),
            spacing=dp(5)
        )

        self.history = Label(
            text="WELCOME ANAS",
            color=(0.55, 0.80, 0.67, 1),
            font_size="17sp",
            halign="right"
        )

        self.display = Label(
            text="0",
            color=WHITE,
            font_size="36sp",
            bold=True,
            halign="right"
        )

        screen.add_widget(self.history)
        screen.add_widget(self.display)

        main.add_widget(screen)

        # BUTTONS

        buttons = [
            ["AC", "DEL", "%", "/"],
            ["7", "8", "9", "*"],
            ["4", "5", "6", "-"],
            ["1", "2", "3", "+"],
            ["+/-", "0", ".", "="]
        ]

        grid = GridLayout(
            cols=4,
            rows=5,
            spacing=dp(10)
        )

        for row in buttons:

            for item in row:

                color = BUTTON

                if item in ["/", "*", "-", "+", "="]:
                    color = GREEN

                if item == "AC":
                    color = (0.35, 0.12, 0.15, 1)

                btn = Button(
                    text=item,
                    font_size="23sp",
                    bold=True,
                    background_normal="",
                    background_color=color,
                    color=WHITE
                )

                btn.bind(
                    on_release=lambda instance, x=item:
                    self.press(x)
                )

                grid.add_widget(btn)

        main.add_widget(grid)

        # FOOTER

        main.add_widget(Label(
            text="DESIGNED BY ANAS ALALFY",
            color=EMERALD,
            font_size="13sp",
            size_hint_y=None,
            height=dp(35)
        ))

        return main

    # CALCULATOR

    def press(self, key):

        current = self.display.text

        if key == "AC":

            self.first = None
            self.operator = None
            self.new_number = True

            self.display.text = "0"
            self.history.text = "WELCOME ANAS"
            return

        if key == "DEL":

            if not self.new_number:
                self.display.text = current[:-1] or "0"
            return

        if key in ["+", "-", "*", "/", "%"]:

            try:

                self.first = float(current)
                self.operator = key
                self.history.text = current + " " + key
                self.new_number = True

            except ValueError:
                pass

            return

        if key == "=":

            if self.first is None or self.operator is None:
                return

            try:

                a = self.first
                b = float(current)
                op = self.operator

                if op == "/" and b == 0:

                    result = "ERROR: ZERO"

                elif op == "+":
                    result = self.format_number(a + b)

                elif op == "-":
                    result = self.format_number(a - b)

                elif op == "*":
                    result = self.format_number(a * b)

                elif op == "/":
                    result = self.format_number(a / b)

                elif op == "%":
                    result = self.format_number(a % b)

                self.history.text = (
                    f"{self.format_number(a)} "
                    f"{op} {self.format_number(b)} ="
                )

                self.display.text = str(result)

            except Exception:

                self.display.text = "ERROR"

            self.first = None
            self.operator = None
            self.new_number = True

            return

        if key == "+/-":

            try:

                if current not in [
                    "ERROR: ZERO",
                    "ERROR"
                ]:

                    self.display.text = str(-float(current))

            except ValueError:
                pass

            return

        if key == ".":

            if self.new_number:

                self.display.text = "0."
                self.new_number = False

            elif "." not in current:

                self.display.text += "."

            return

        if key.isdigit():

            if self.new_number or current in [
                "ERROR: ZERO",
                "ERROR"
            ]:

                self.display.text = key
                self.new_number = False

            else:

                self.display.text += key

    @staticmethod
    def format_number(number):

        if number == int(number):
            return str(int(number))

        return str(round(number, 8))


if __name__ == "__main__":
    AnasCalculator().run()
