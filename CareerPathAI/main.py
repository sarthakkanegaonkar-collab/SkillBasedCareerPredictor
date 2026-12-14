import json
import os
from datetime import date

from kivy.app import App
from kivy.core.window import Window
from kivy.metrics import dp, sp
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.uix.progressbar import ProgressBar
from kivy.uix.screenmanager import Screen, ScreenManager
from kivy.uix.scrollview import ScrollView
from kivy.uix.slider import Slider
from kivy.uix.textinput import TextInput

import engine
from careers import SKILLS

INK, AMBER, WHITE = (0.08, 0.16, 0.24, 1), (0.95, 0.69, 0.20, 1), (0.96, 0.97, 0.98, 1)


def text(value, size=16, color=WHITE):
    label = Label(text=value, font_size=sp(size), color=color, size_hint_y=None,
                  halign="left", markup=False)
    label.bind(width=lambda w, v: setattr(w, "text_size", (v, None)),
               texture_size=lambda w, v: setattr(w, "height", v[1] + dp(6)))
    return label


def button(value, action):
    b = Button(text=value, size_hint_y=None, height=dp(52), font_size=sp(17),
               background_normal="", background_color=AMBER, color=INK)
    b.bind(on_release=lambda *_: action())
    return b


def page(name):
    screen = Screen(name=name)
    box = BoxLayout(orientation="vertical", padding=dp(18), spacing=dp(8), size_hint_y=None)
    box.bind(minimum_height=box.setter("height"))
    scroll = ScrollView(do_scroll_x=False)
    scroll.add_widget(box)
    screen.add_widget(scroll)
    return screen, box


class CareerApp(App):
    title = "CareerPath AI"

    def build(self):
        Window.clearcolor = INK
        Window.bind(on_keyboard=self.on_back)
        self.history_path = os.path.join(self.user_data_dir, "history.json")
        self.previous = {}
        self.sm = ScreenManager()
        form, box = page("form")
        box.add_widget(text("CareerPath AI", 30, AMBER))
        box.add_widget(text("Fill in your profile and rate each skill from 1 to 10."))
        self.fields = []
        for hint in ("Name", "Branch and current year", "CGPA or percentage"):
            field = TextInput(hint_text=hint, multiline=False, size_hint_y=None, height=dp(46))
            self.fields.append(field)
            box.add_widget(field)
        self.sliders = []
        for skill in SKILLS:
            label = text(f"{skill}: 5")
            slider = Slider(min=1, max=10, value=5, step=1, size_hint_y=None, height=dp(44))
            slider.bind(value=lambda w, v, l=label, s=skill: setattr(l, "text", f"{s}: {int(v)}"))
            self.sliders.append(slider)
            box.add_widget(label)
            box.add_widget(slider)
        box.add_widget(button("Predict my career", self.show_results))
        box.add_widget(button("View past predictions", self.show_history))
        self.sm.add_widget(form)
        results, self.results_box = page("results")
        self.sm.add_widget(results)
        return self.sm

    def on_back(self, window, key, *args):
        if key == 27 and self.sm.current != "form":
            self.sm.current = "form"
            return True
        return False

    def load_history(self):
        try:
            with open(self.history_path) as f:
                return json.load(f)
        except (OSError, ValueError):
            return []

    def show_results(self):
        ratings = [s.value for s in self.sliders]
        top = engine.predict(ratings)
        best = top[0][0]
        box = self.results_box
        box.clear_widgets()
        box.add_widget(text(f"Results for {self.fields[0].text or 'you'}", 24, AMBER))
        for career, score in top:
            change = ""
            if career in self.previous:
                change = f" ({score - self.previous[career]:+.0f} since last run)"
            box.add_widget(text(f"{career}: {score:.0f}%{change}", 18))
            box.add_widget(ProgressBar(max=100, value=score, size_hint_y=None, height=dp(14)))
        self.previous = dict(top)
        box.add_widget(text("Percentages are model votes on synthetic data, not a guarantee.", 13))
        box.add_widget(text("Your strongest skills for " + best, 20, AMBER))
        box.add_widget(text(", ".join(engine.strengths(best, ratings))))
        box.add_widget(text("Skill gaps", 20, AMBER))
        for skill, have, need in engine.gaps(best, ratings):
            box.add_widget(text(f"{skill}: {have} of {need}"))
            box.add_widget(ProgressBar(max=need, value=have, size_hint_y=None, height=dp(14)))
        box.add_widget(text("Learning roadmap", 20, AMBER))
        for line in engine.roadmap(best, ratings):
            box.add_widget(text(line, 15))
        box.add_widget(button("Change ratings (what-if)", lambda: setattr(self.sm, "current", "form")))

        history = self.load_history()
        history.append(f"{date.today()}: {best} ({top[0][1]:.0f}%)")
        with open(self.history_path, "w") as f:
            json.dump(history[-20:], f)
        self.sm.current = "results"

    def show_history(self):
        box = self.results_box
        box.clear_widgets()
        box.add_widget(text("Past predictions", 24, AMBER))
        for line in reversed(self.load_history()) or []:
            box.add_widget(text(line))
        box.add_widget(button("Back", lambda: setattr(self.sm, "current", "form")))
        self.sm.current = "results"


if __name__ == "__main__":
    CareerApp().run()
