import hashlib
import hmac
import os
import random
import secrets
from datetime import datetime

from kivy.app import App
from kivy.animation import Animation
from kivy.clock import Clock
from kivy.core.window import Window
from kivy.graphics import Color, RoundedRectangle
from kivy.metrics import dp, sp
from kivy.storage.jsonstore import JsonStore
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.gridlayout import GridLayout
from kivy.uix.label import Label
from kivy.uix.progressbar import ProgressBar
from kivy.uix.screenmanager import FadeTransition, Screen, ScreenManager
from kivy.uix.scrollview import ScrollView
from kivy.uix.textinput import TextInput
from kivy.uix.widget import Widget
from kivy.utils import platform


PALETTE = {
    "background": "#101918",
    "surface": "#1B2825",
    "surface_light": "#263631",
    "text": "#F4F2E9",
    "muted": "#A4B5AC",
    "mint": "#65D6A4",
    "yellow": "#F4C95D",
    "coral": "#F17B68",
    "red": "#E86A69",
    "green": "#49B88B",
    "science": "#238A7A",
    "geography": "#558D58",
    "history": "#B86D46",
    "tech": "#477E91",
    "animals": "#A75158",
}

STAGES = {
    "Science": {
        "emoji": "🔬", "color": "science", "questions": [
            {"q": "Which planet is known as the Red Planet?", "o": ["Venus", "Mars", "Jupiter", "Saturn"], "a": "Mars", "e": "🪐"},
            {"q": "What is the chemical symbol for gold?", "o": ["Go", "Gd", "Au", "Ag"], "a": "Au", "e": "🥇"},
            {"q": "Which element has the symbol O?", "o": ["Osmium", "Oxygen", "Gold", "Oganesson"], "a": "Oxygen", "e": "⚗️"},
            {"q": "What is the approximate speed of light?", "o": ["300,000 km/s", "150,000 km/s", "1,000 km/s", "3,000 km/s"], "a": "300,000 km/s", "e": "💡"},
            {"q": "What gas do plants absorb from the air?", "o": ["Oxygen", "Nitrogen", "Carbon Dioxide", "Hydrogen"], "a": "Carbon Dioxide", "e": "🌿"},
            {"q": "What is the chemical formula for water?", "o": ["CO2", "H2O", "O2", "NaCl"], "a": "H2O", "e": "💧"},
            {"q": "Which force pulls objects toward Earth?", "o": ["Friction", "Gravity", "Magnetism", "Pressure"], "a": "Gravity", "e": "🍎"},
            {"q": "What unit measures electric current?", "o": ["Volt", "Watt", "Ampere", "Ohm"], "a": "Ampere", "e": "⚡"},
            {"q": "Which organ pumps blood around the body?", "o": ["Lung", "Brain", "Heart", "Kidney"], "a": "Heart", "e": "❤️"},
            {"q": "What is the center of an atom called?", "o": ["Electron", "Nucleus", "Cell", "Molecule"], "a": "Nucleus", "e": "⚛️"},
            {"q": "How many bones are in a typical adult human body?", "o": ["106", "206", "306", "406"], "a": "206", "e": "🦴"},
            {"q": "Which gas makes up most of Earth's atmosphere?", "o": ["Oxygen", "Carbon dioxide", "Nitrogen", "Hydrogen"], "a": "Nitrogen", "e": "🌬️"},
            {"q": "What process do plants use to make food from sunlight?", "o": ["Digestion", "Photosynthesis", "Evaporation", "Fermentation"], "a": "Photosynthesis", "e": "🌱"},
            {"q": "What is Earth's natural satellite?", "o": ["Mars", "The Moon", "The Sun", "Venus"], "a": "The Moon", "e": "🌙"},
            {"q": "At what temperature does water boil at sea level?", "o": ["0°C", "50°C", "100°C", "150°C"], "a": "100°C", "e": "🌡️"},
        ],
    },
    "Geography": {
        "emoji": "🌍", "color": "geography", "questions": [
            {"q": "How many continents are there on Earth?", "o": ["5", "6", "7", "8"], "a": "7", "e": "🌍"},
            {"q": "What is the largest ocean?", "o": ["Atlantic", "Indian", "Arctic", "Pacific"], "a": "Pacific", "e": "🌊"},
            {"q": "Which country has the most people?", "o": ["USA", "India", "China", "Indonesia"], "a": "India", "e": "👥"},
            {"q": "What is the capital of Japan?", "o": ["Seoul", "Beijing", "Tokyo", "Bangkok"], "a": "Tokyo", "e": "🗼"},
            {"q": "Which is the longest river?", "o": ["Amazon", "Nile", "Yangtze", "Mississippi"], "a": "Nile", "e": "🏞️"},
            {"q": "What is the largest continent by area?", "o": ["Africa", "Asia", "Europe", "South America"], "a": "Asia", "e": "🗺️"},
            {"q": "Which desert covers much of North Africa?", "o": ["Gobi Desert", "Sahara Desert", "Mojave Desert", "Atacama Desert"], "a": "Sahara Desert", "e": "🏜️"},
            {"q": "What is the capital of Canada?", "o": ["Toronto", "Vancouver", "Ottawa", "Montreal"], "a": "Ottawa", "e": "🍁"},
            {"q": "Which ocean lies between Africa and Australia?", "o": ["Atlantic Ocean", "Arctic Ocean", "Indian Ocean", "Southern Ocean"], "a": "Indian Ocean", "e": "🌊"},
            {"q": "Which imaginary line divides the Northern and Southern Hemispheres?", "o": ["Equator", "Prime Meridian", "Tropic of Cancer", "Arctic Circle"], "a": "Equator", "e": "🌐"},
            {"q": "Which mountain is highest above sea level?", "o": ["K2", "Mount Kilimanjaro", "Mount Everest", "Denali"], "a": "Mount Everest", "e": "⛰️"},
            {"q": "What is the capital city of France?", "o": ["Lyon", "Paris", "Nice", "Marseille"], "a": "Paris", "e": "🗼"},
            {"q": "Which country is often described as being shaped like a boot?", "o": ["Greece", "Italy", "Portugal", "Croatia"], "a": "Italy", "e": "👢"},
            {"q": "On which continent is most of the Amazon rainforest?", "o": ["Africa", "Asia", "South America", "Australia"], "a": "South America", "e": "🌳"},
            {"q": "What is the capital of Kenya?", "o": ["Lagos", "Nairobi", "Accra", "Kampala"], "a": "Nairobi", "e": "🦒"},
        ],
    },
    "History": {
        "emoji": "🏛️", "color": "history", "questions": [
            {"q": "In which year did World War II end?", "o": ["1943", "1944", "1945", "1946"], "a": "1945", "e": "⚔️"},
            {"q": "Who was the first President of the USA?", "o": ["Lincoln", "Washington", "Jefferson", "Adams"], "a": "Washington", "e": "🎩"},
            {"q": "Which ancient wonder was in Egypt?", "o": ["Hanging Gardens", "Colossus", "Great Pyramid", "Lighthouse"], "a": "Great Pyramid", "e": "🔺"},
            {"q": "The Renaissance began in which country?", "o": ["France", "Italy", "Spain", "Germany"], "a": "Italy", "e": "🎨"},
            {"q": "Who painted the Mona Lisa?", "o": ["Van Gogh", "Picasso", "Da Vinci", "Michelangelo"], "a": "Da Vinci", "e": "🖼️"},
            {"q": "Who was the first person to walk on the Moon?", "o": ["Buzz Aldrin", "Neil Armstrong", "Yuri Gagarin", "John Glenn"], "a": "Neil Armstrong", "e": "🌕"},
            {"q": "In what year did the Berlin Wall fall?", "o": ["1979", "1989", "1991", "1999"], "a": "1989", "e": "🧱"},
            {"q": "Which ship sank in 1912 after hitting an iceberg?", "o": ["Lusitania", "Titanic", "Bismarck", "Endurance"], "a": "Titanic", "e": "🚢"},
            {"q": "Which civilization built Machu Picchu?", "o": ["Maya", "Aztec", "Inca", "Olmec"], "a": "Inca", "e": "🏔️"},
            {"q": "What was the name of the ship that carried the Pilgrims to North America in 1620?", "o": ["Endeavour", "Mayflower", "Beagle", "Santa Maria"], "a": "Mayflower", "e": "⛵"},
            {"q": "Who led India's nonviolent independence movement?", "o": ["Jawaharlal Nehru", "Mahatma Gandhi", "Subhas Chandra Bose", "Sardar Patel"], "a": "Mahatma Gandhi", "e": "🕊️"},
            {"q": "Which invention is Johannes Gutenberg best known for?", "o": ["Steam engine", "Printing press", "Telescope", "Telephone"], "a": "Printing press", "e": "📖"},
            {"q": "In which ancient Greek city were the original Olympic Games held?", "o": ["Athens", "Sparta", "Olympia", "Corinth"], "a": "Olympia", "e": "🏺"},
            {"q": "Which US document was adopted in 1776?", "o": ["US Constitution", "Bill of Rights", "Declaration of Independence", "Emancipation Proclamation"], "a": "Declaration of Independence", "e": "📜"},
            {"q": "What is the name for the writing system used in ancient Egypt?", "o": ["Cuneiform", "Hieroglyphs", "Latin", "Sanskrit"], "a": "Hieroglyphs", "e": "🔣"},
        ],
    },
    "Tech": {
        "emoji": "💻", "color": "tech", "questions": [
            {"q": "Which language is primarily used for data science?", "o": ["Java", "Python", "C++", "PHP"], "a": "Python", "e": "🐍"},
            {"q": "What does CPU stand for?", "o": ["Central Process Unit", "Central Processing Unit", "Computer Personal Unit", "Control Processing Unit"], "a": "Central Processing Unit", "e": "🧠"},
            {"q": "What does HTML stand for?", "o": ["HyperText Markup Language", "HighText Machine Language", "HyperTool Multi Language", "Hyperlink Text Mark Language"], "a": "HyperText Markup Language", "e": "🌐"},
            {"q": "Who created Linux?", "o": ["Bill Gates", "Linus Torvalds", "Steve Jobs", "Mark Zuckerberg"], "a": "Linus Torvalds", "e": "🐧"},
            {"q": "Binary 1010 equals which decimal?", "o": ["8", "10", "12", "14"], "a": "10", "e": "🔢"},
            {"q": "What does RAM stand for?", "o": ["Read Access Memory", "Random Access Memory", "Rapid Array Module", "Run Active Mode"], "a": "Random Access Memory", "e": "🧠"},
            {"q": "What does USB stand for?", "o": ["Universal Serial Bus", "United System Board", "Universal Storage Block", "User Service Band"], "a": "Universal Serial Bus", "e": "🔌"},
            {"q": "Which two digits are used in the binary number system?", "o": ["0 and 1", "1 and 2", "0 and 9", "2 and 8"], "a": "0 and 1", "e": "🔢"},
            {"q": "What kind of software is Android?", "o": ["Spreadsheet", "Operating system", "Web browser", "Programming language"], "a": "Operating system", "e": "📱"},
            {"q": "What does URL stand for?", "o": ["Universal Reference Link", "Uniform Resource Locator", "Unified Routing List", "User Registration Line"], "a": "Uniform Resource Locator", "e": "🔗"},
            {"q": "What is the main circuit board inside a computer called?", "o": ["Hard drive", "Motherboard", "Power supply", "Graphics card"], "a": "Motherboard", "e": "🖥️"},
            {"q": "Which company develops the Windows operating system?", "o": ["Apple", "Microsoft", "Google", "IBM"], "a": "Microsoft", "e": "🪟"},
            {"q": "What does Wi-Fi let devices connect to wirelessly?", "o": ["A power supply", "A network", "A printer cable", "A keyboard"], "a": "A network", "e": "📶"},
            {"q": "Which component is often called the computer's brain?", "o": ["CPU", "Mouse", "Monitor", "Router"], "a": "CPU", "e": "⚙️"},
            {"q": "What does AI stand for?", "o": ["Automated Internet", "Artificial Intelligence", "Advanced Interface", "Applied Information"], "a": "Artificial Intelligence", "e": "🤖"},
        ],
    },
    "Animals": {
        "emoji": "🦁", "color": "animals", "questions": [
            {"q": "What is the largest mammal?", "o": ["Elephant", "Blue Whale", "Giraffe", "Polar Bear"], "a": "Blue Whale", "e": "🐋"},
            {"q": "What is the fastest land animal?", "o": ["Lion", "Cheetah", "Horse", "Leopard"], "a": "Cheetah", "e": "🐆"},
            {"q": "Which bird cannot fly?", "o": ["Eagle", "Penguin", "Parrot", "Sparrow"], "a": "Penguin", "e": "🐧"},
            {"q": "How many legs does a spider have?", "o": ["6", "8", "10", "12"], "a": "8", "e": "🕷️"},
            {"q": "Which animal is known as the king of the jungle?", "o": ["Tiger", "Elephant", "Lion", "Bear"], "a": "Lion", "e": "🦁"},
            {"q": "Which mammal is capable of true powered flight?", "o": ["Flying squirrel", "Bat", "Sugar glider", "Lemur"], "a": "Bat", "e": "🦇"},
            {"q": "What is a young frog called?", "o": ["Chick", "Tadpole", "Cub", "Larva"], "a": "Tadpole", "e": "🐸"},
            {"q": "What do honeybees collect from flowers to make honey?", "o": ["Nectar", "Seeds", "Sap", "Pollen only"], "a": "Nectar", "e": "🐝"},
            {"q": "What is a group of lions called?", "o": ["Pack", "Pride", "Flock", "Colony"], "a": "Pride", "e": "🦁"},
            {"q": "Which animal is known for its black-and-white stripes?", "o": ["Zebra", "Okapi", "Skunk", "Badger"], "a": "Zebra", "e": "🦓"},
            {"q": "What is the tallest living land animal?", "o": ["Elephant", "Giraffe", "Ostrich", "Camel"], "a": "Giraffe", "e": "🦒"},
            {"q": "How many hearts does an octopus have?", "o": ["One", "Two", "Three", "Four"], "a": "Three", "e": "🐙"},
            {"q": "What is a young sheep called?", "o": ["Foal", "Lamb", "Calf", "Kid"], "a": "Lamb", "e": "🐑"},
            {"q": "Which bird is well known for mimicking human speech?", "o": ["Parrot", "Penguin", "Swan", "Albatross"], "a": "Parrot", "e": "🦜"},
            {"q": "Which living cat species is the largest?", "o": ["Cheetah", "Lion", "Tiger", "Leopard"], "a": "Tiger", "e": "🐅"},
        ],
    },
}

DIFFICULTIES = {
    "Easy": {"time": 20, "multiplier": 1, "color": "green"},
    "Medium": {"time": 15, "multiplier": 2, "color": "yellow"},
    "Hard": {"time": 10, "multiplier": 3, "color": "coral"},
}


def normalize_answer(value):
    return "".join(character.casefold() for character in str(value) if character.isalnum())


def password_digest(password, salt):
    return hashlib.pbkdf2_hmac("sha256", password.encode("utf-8"), salt, 180_000).hex()


def reveal_widgets(widgets, stagger=0.045, duration=0.24):
    for index, widget in enumerate(widgets):
        widget.opacity = 0

        def reveal(_dt, target=widget):
            Animation(opacity=1, duration=duration, t="out_cubic").start(target)

        Clock.schedule_once(reveal, index * stagger)


def pulse_widget(widget):
    Animation.cancel_all(widget, "opacity")
    widget.opacity = 0.45
    Animation(opacity=1, duration=0.22, t="out_quad").start(widget)


def rgba(color, alpha=1):
    value = PALETTE.get(color, color).lstrip("#")
    return tuple(int(value[index:index + 2], 16) / 255 for index in (0, 2, 4)) + (alpha,)


class Surface(BoxLayout):
    def __init__(self, color="surface", radius=14, **kwargs):
        super().__init__(**kwargs)
        self._radius = dp(radius)
        with self.canvas.before:
            Color(*rgba(color))
            self._shape = RoundedRectangle(pos=self.pos, size=self.size, radius=[self._radius])
        self.bind(pos=self._sync_shape, size=self._sync_shape)

    def _sync_shape(self, *_):
        self._shape.pos = self.pos
        self._shape.size = self.size


class GameButton(Button):
    def __init__(self, fill="surface_light", font_size=16, **kwargs):
        super().__init__(**kwargs)
        self._fill = rgba(fill)
        self.background_normal = ""
        self.background_down = ""
        self.background_color = (0, 0, 0, 0)
        self.color = rgba("text")
        self.font_size = sp(font_size)
        self.bold = True
        self.halign = "center"
        self.valign = "middle"
        self.padding = (dp(12), dp(8))
        with self.canvas.before:
            self._canvas_color = Color(*self._fill)
            self._shape = RoundedRectangle(pos=self.pos, size=self.size, radius=[dp(12)])
        self.bind(pos=self._sync_shape, size=self._sync_shape, state=self._sync_color)
        self.bind(size=self._sync_text)
        self._sync_text()

    def set_fill(self, fill):
        self._fill = rgba(fill)
        self._sync_color()

    def _sync_shape(self, *_):
        self._shape.pos = self.pos
        self._shape.size = self.size

    def _sync_color(self, *_):
        factor = 0.78 if self.state == "down" else 1
        self._canvas_color.rgba = tuple(value * factor for value in self._fill[:3]) + (self._fill[3],)

    def _sync_text(self, *_):
        self.text_size = (max(0, self.width - dp(20)), max(0, self.height - dp(12)))


class WrappedLabel(Label):
    def __init__(self, **kwargs):
        kwargs.setdefault("size_hint_y", None)
        super().__init__(**kwargs)
        self.bind(width=self._set_text_width, texture_size=self._set_height)
        Clock.schedule_once(self._set_text_width, 0)

    def _set_text_width(self, *_):
        self.text_size = (max(0, self.width), None)

    def _set_height(self, *_):
        self.height = max(dp(24), self.texture_size[1] + dp(8))


def label(text, size=16, color="text", bold=False, height=34, **kwargs):
    kwargs.setdefault("halign", "left")
    kwargs.setdefault("valign", "middle")
    kwargs.setdefault("size_hint_y", None)
    kwargs.setdefault("height", dp(height))
    return Label(text=text, font_size=sp(size), color=rgba(color), bold=bold, **kwargs)


def header(title, on_back):
    row = BoxLayout(size_hint_y=None, height=dp(48), spacing=dp(10))
    back = GameButton(text="‹", fill="surface_light", font_size=27, size_hint_x=None, width=dp(48))
    back.bind(on_release=lambda *_: on_back())
    row.add_widget(back)
    row.add_widget(label(title, size=19, bold=True))
    return row


def scroll_column(padding=18, spacing=12):
    content = BoxLayout(orientation="vertical", size_hint_y=None, padding=(dp(padding), dp(padding)), spacing=dp(spacing))
    content.bind(minimum_height=content.setter("height"))
    scroll = ScrollView(do_scroll_x=False, bar_width=dp(3), scroll_type=["bars", "content"])
    scroll.add_widget(content)
    return scroll, content


class AccountScreen(Screen):
    def __init__(self, app, **kwargs):
        super().__init__(**kwargs)
        self.app = app
        self.layout = BoxLayout()
        self.add_widget(self.layout)
        self._render()

    def _render(self):
        self.layout.clear_widgets()
        scroll, content = scroll_column(padding=22, spacing=13)
        content.add_widget(Widget(size_hint_y=None, height=dp(12)))
        content.add_widget(label("Q", size=56, color="mint", bold=True, height=82, halign="center"))
        content.add_widget(label("QUIZ CLUB", size=13, color="yellow", bold=True, height=26, halign="center"))
        content.add_widget(WrappedLabel(
            text="Your next winning streak starts here.",
            font_size=sp(24), bold=True, color=rgba("text"), halign="center", valign="middle",
        ))
        content.add_widget(label("Create a local profile or sign in to keep your scores on this device.", size=13, color="muted", height=50, halign="center"))

        self.username_input = TextInput(
            hint_text="Username (3–20 characters)", multiline=False,
            size_hint_y=None, height=dp(54), font_size=sp(16), padding=(dp(14), dp(14)),
            background_normal="", background_active="", background_color=rgba("surface"),
            foreground_color=rgba("text"), hint_text_color=rgba("muted"), cursor_color=rgba("mint"),
        )
        self.password_input = TextInput(
            hint_text="Password (at least 6 characters)", multiline=False, password=True,
            size_hint_y=None, height=dp(54), font_size=sp(16), padding=(dp(14), dp(14)),
            background_normal="", background_active="", background_color=rgba("surface"),
            foreground_color=rgba("text"), hint_text_color=rgba("muted"), cursor_color=rgba("mint"),
        )
        self.password_input.bind(on_text_validate=lambda *_: self.sign_in())
        content.add_widget(self.username_input)
        content.add_widget(self.password_input)
        self.message_label = label("", size=12, color="coral", height=30, halign="center")
        content.add_widget(self.message_label)

        sign_in = GameButton(text="SIGN IN", fill="mint", font_size=15, size_hint_y=None, height=dp(52))
        sign_in.color = rgba("background")
        sign_in.bind(on_release=lambda *_: self.sign_in())
        content.add_widget(sign_in)
        create = GameButton(text="CREATE ACCOUNT", fill="surface_light", font_size=14, size_hint_y=None, height=dp(50))
        create.bind(on_release=lambda *_: self.create_account())
        content.add_widget(create)
        guest = GameButton(text="PLAY AS GUEST", fill="surface", font_size=13, size_hint_y=None, height=dp(48))
        guest.bind(on_release=lambda *_: self.app.play_as_guest())
        content.add_widget(guest)
        content.add_widget(label("Profiles and scores stay on this device.", size=11, color="muted", height=26, halign="center"))
        self.reveal_items = [self.username_input, self.password_input, sign_in, create, guest]
        self.layout.add_widget(scroll)

    def on_enter(self, *_):
        reveal_widgets(self.reveal_items, stagger=0.055)

    def sign_in(self):
        self.app.sign_in(self.username_input.text, self.password_input.text)

    def create_account(self):
        self.app.create_account(self.username_input.text, self.password_input.text)

    def set_message(self, message, color="coral"):
        self.message_label.text = message
        self.message_label.color = rgba(color)

    def clear_form(self):
        self.password_input.text = ""
        self.message_label.text = ""


class HomeScreen(Screen):
    def __init__(self, app, **kwargs):
        super().__init__(**kwargs)
        self.app = app
        scroll, content = scroll_column(spacing=14)
        self.add_widget(scroll)
        brand = BoxLayout(size_hint_y=None, height=dp(35))
        brand.add_widget(label("QUIZ CLUB", size=14, color="mint", bold=True, height=35))
        brand.add_widget(label("OFFLINE PLAY", size=11, color="muted", height=35, halign="right"))
        self.profile_button = GameButton(text="GUEST", fill="surface_light", font_size=10, size_hint_x=None, width=dp(86), size_hint_y=None, height=dp(34))
        self.profile_button.bind(on_release=lambda *_: self.app.open_account())
        brand.add_widget(self.profile_button)
        content.add_widget(brand)

        intro = Surface(orientation="vertical", padding=(dp(18), dp(12)), spacing=dp(3), size_hint_y=None, height=dp(142))
        intro.add_widget(label("75 QUESTIONS  ·  5 TOPICS  ·  2 WAYS TO PLAY", size=11, color="yellow", bold=True, height=24))
        intro.add_widget(WrappedLabel(text="Choose your challenge", font_size=sp(27), bold=True, color=rgba("text")))
        intro.add_widget(label("Build a streak, beat the clock, set a new best.", size=13, color="muted", height=30))
        content.add_widget(intro)
        self.stats_label = label("", size=12, color="muted", height=26)
        content.add_widget(self.stats_label)

        grid = GridLayout(cols=2, spacing=dp(10), size_hint_y=None)
        grid.bind(minimum_height=grid.setter("height"))
        self.topic_tiles = []
        for stage_name, stage in STAGES.items():
            best = self.app.stats["bests"].get(stage_name, 0)
            tile = GameButton(
                text=f"{stage['emoji']}\n{stage_name.upper()}\n15 QUESTIONS  ·  BEST {best}",
                fill=stage["color"], font_size=15, size_hint_y=None, height=dp(116),
            )
            tile.bind(on_release=lambda _button, name=stage_name: self.app.open_difficulty(name))
            grid.add_widget(tile)
            self.topic_tiles.append(tile)
        content.add_widget(grid)
        leaderboard = GameButton(text="VIEW LOCAL LEADERBOARD", fill="yellow", font_size=14, size_hint_y=None, height=dp(52))
        leaderboard.color = rgba("background")
        leaderboard.bind(on_release=lambda *_: self.app.open_leaderboard())
        content.add_widget(leaderboard)
        self.reveal_items = [brand, intro, self.stats_label, *self.topic_tiles, leaderboard]
        self.refresh_stats()

    def on_enter(self, *_):
        reveal_widgets(self.reveal_items, stagger=0.035)

    def refresh_stats(self):
        games = self.app.stats["games"]
        best = max(self.app.stats["bests"].values(), default=0)
        self.profile_button.text = self.app.profile_name[:12].upper()
        self.stats_label.text = f"{games} rounds played     ·     personal best {best}"


class DifficultyScreen(Screen):
    def __init__(self, app, **kwargs):
        super().__init__(**kwargs)
        self.app = app
        self.mode_buttons = {}

    def show_stage(self, stage_name):
        self.clear_widgets()
        layout = BoxLayout(orientation="vertical", padding=dp(18), spacing=dp(14))
        top_bar = header("PICK YOUR PACE", self.app.open_home)
        layout.add_widget(top_bar)
        scroll, content = scroll_column(padding=0, spacing=12)
        stage = STAGES[stage_name]
        stage_label = label(f"{stage['emoji']}  {stage_name}", size=27, bold=True, height=48)
        content.add_widget(stage_label)
        mode_label = label("CHOOSE A PLAY STYLE", size=12, color="muted", bold=True, height=28)
        content.add_widget(mode_label)
        mode_row = BoxLayout(size_hint_y=None, height=dp(78), spacing=dp(10))
        self.mode_buttons = {}
        self.difficulty_buttons = []
        for mode, title, caption in (
            ("classic", "CLASSIC", "Pick from 4 answers"),
            ("words", "WORD COMPLETION", "Type the missing answer"),
        ):
            selected = self.app.mode == mode
            button = GameButton(
                text=f"{title}\n{caption}",
                fill="mint" if selected else "surface_light",
                font_size=13,
                size_hint_y=None,
                height=dp(78),
            )
            if selected:
                button.color = rgba("background")
            button.bind(on_release=lambda _button, value=mode: self.select_mode(value))
            self.mode_buttons[mode] = button
            mode_row.add_widget(button)
        content.add_widget(mode_row)
        difficulty_label = label("CHOOSE DIFFICULTY", size=12, color="muted", bold=True, height=28)
        content.add_widget(difficulty_label)
        for name, config in DIFFICULTIES.items():
            button = GameButton(
                text=f"{name.upper()}\n{config['time']} seconds per question     ·     {config['multiplier']}× points",
                fill=config["color"], font_size=16, size_hint_y=None, height=dp(92),
            )
            button.bind(on_release=lambda _button, difficulty=name: self.app.start_quiz(difficulty, self.app.mode))
            content.add_widget(button)
            self.difficulty_buttons.append(button)
        layout.add_widget(scroll)
        self.add_widget(layout)
        self.reveal_items = [top_bar, stage_label, mode_label, *self.mode_buttons.values(), difficulty_label, *self.difficulty_buttons]

    def on_enter(self, *_):
        reveal_widgets(getattr(self, "reveal_items", []), stagger=0.045)

    def select_mode(self, mode):
        self.app.mode = mode
        for name, button in self.mode_buttons.items():
            selected = name == mode
            button.set_fill("mint" if selected else "surface_light")
            button.color = rgba("background" if selected else "text")


class QuestionScreen(Screen):
    def __init__(self, app, **kwargs):
        super().__init__(**kwargs)
        self.app = app
        self.timer_event = None
        self.answer_buttons = {}

    def stop_timer(self):
        if self.timer_event is not None:
            self.timer_event.cancel()
            self.timer_event = None

    def show_question(self):
        self.stop_timer()
        self.clear_widgets()
        self.answer_buttons = {}
        self.app.answered = False
        self.letter_buttons = []
        self.selected_tiles = []
        self.answer_preview = None
        self.backspace_button = None
        self.submit_button = None
        question = self.app.questions[self.app.current_index]
        layout = BoxLayout(orientation="vertical", padding=(dp(18), dp(12)), spacing=dp(10))
        top = BoxLayout(size_hint_y=None, height=dp(46), spacing=dp(10))
        exit_button = GameButton(text="EXIT", fill="surface_light", font_size=12, size_hint_x=None, width=dp(64))
        exit_button.bind(on_release=lambda *_: self.app.open_home())
        top.add_widget(exit_button)
        top.add_widget(label(f"{self.app.stage_name.upper()}  ·  {self.app.difficulty.upper()}", size=12, color=STAGES[self.app.stage_name]["color"], bold=True))
        self.timer_label = label("", size=14, color="yellow", bold=True, height=40, halign="right", size_hint_x=None, width=dp(58))
        top.add_widget(self.timer_label)
        layout.add_widget(top)
        self.progress = ProgressBar(max=len(self.app.questions), value=max(0, self.app.current_index - 1), size_hint_y=None, height=dp(5))
        layout.add_widget(self.progress)
        mode_title = "WORD RUN" if self.app.mode == "words" else "CLASSIC"
        layout.add_widget(label(f"{mode_title}  ·  QUESTION {self.app.current_index + 1}/{len(self.app.questions)}  ·  {self.app.score} PTS", size=12, color="muted", height=34))
        layout.add_widget(Widget(size_hint_y=0.12))
        layout.add_widget(label(question["e"], size=46, height=72, halign="center"))
        prompt = WrappedLabel(text=question["q"], font_size=sp(24), bold=True, color=rgba("text"), halign="center", valign="middle")
        prompt.bind(width=lambda widget, width: setattr(widget, "text_size", (width - dp(8), None)))
        layout.add_widget(prompt)
        layout.add_widget(Widget(size_hint_y=0.05))
        if self.app.mode == "words":
            self.word_solution = question["a"]
            self.answer_preview = label(self._masked_word(), size=19, color="text", bold=True, height=56, halign="center")
            answer_card = Surface(orientation="vertical", padding=(dp(10), dp(4)), size_hint_y=None, height=dp(64))
            answer_card.add_widget(self.answer_preview)
            layout.add_widget(answer_card)
            layout.add_widget(label("TAP LETTERS IN ORDER", size=11, color="muted", bold=True, height=24, halign="center"))

            answer_letters = [character.upper() for character in self.word_solution if character.isalnum()]
            extras = random.choices("ABCDEFGHIJKLMNOPQRSTUVWXYZ", k=min(4, max(2, len(answer_letters) // 5)))
            self.letter_tokens = answer_letters + extras
            random.shuffle(self.letter_tokens)
            letter_grid = GridLayout(cols=7, spacing=dp(4), size_hint_y=None)
            letter_grid.bind(minimum_height=letter_grid.setter("height"))
            for tile_index, character in enumerate(self.letter_tokens):
                tile = GameButton(text=character, fill="surface_light", font_size=15, size_hint_y=None, height=dp(40))
                tile.bind(on_release=lambda _button, index=tile_index: self.select_letter(index))
                self.letter_buttons.append(tile)
                letter_grid.add_widget(tile)
            layout.add_widget(letter_grid)

            controls = BoxLayout(size_hint_y=None, height=dp(46), spacing=dp(8))
            self.backspace_button = GameButton(text="⌫ UNDO", fill="surface_light", font_size=12, size_hint_x=0.42, disabled=True)
            self.backspace_button.bind(on_release=lambda *_: self.undo_letter())
            clear_button = GameButton(text="CLEAR", fill="surface_light", font_size=12, size_hint_x=0.32)
            clear_button.bind(on_release=lambda *_: self.clear_letters())
            self.submit_button = GameButton(text="CHECK", fill="mint", font_size=13, size_hint_x=0.5, disabled=True)
            self.submit_button.color = rgba("background")
            self.submit_button.bind(on_release=lambda *_: self.submit_answer())
            controls.add_widget(self.backspace_button)
            controls.add_widget(clear_button)
            controls.add_widget(self.submit_button)
            layout.add_widget(controls)
        else:
            for index, option in enumerate(question["o"]):
                button = GameButton(text=f"{chr(65 + index)}    {option}", fill="surface", font_size=15, size_hint_y=None, height=dp(58))
                button.bind(on_release=lambda _button, answer=option: self.app.answer(answer))
                self.answer_buttons[option] = button
                layout.add_widget(button)
        self.feedback = label("", size=13, color="muted", height=36, halign="center")
        layout.add_widget(self.feedback)
        self.next_button = GameButton(text="NEXT QUESTION", fill="mint", font_size=14, size_hint_y=None, height=dp(50), opacity=0, disabled=True)
        self.next_button.bind(on_release=lambda *_: self.app.next_question())
        layout.add_widget(self.next_button)
        self.add_widget(layout)
        animated_items = [top, self.progress, prompt]
        if self.app.mode == "words":
            animated_items.extend([self.answer_preview, *self.letter_buttons, self.backspace_button, self.submit_button])
        else:
            animated_items.extend(self.answer_buttons.values())
        reveal_widgets(animated_items, stagger=0.035, duration=0.20)
        Animation(value=self.app.current_index, duration=0.3, t="out_cubic").start(self.progress)
        self._update_timer_label()
        self.timer_event = Clock.schedule_interval(self._tick, 1)

    def submit_answer(self):
        if self.app.mode == "words":
            selected = "".join(character for _, character in self.selected_tiles)
            self.app.answer(selected)

    def _masked_word(self):
        selected = iter(character for _, character in self.selected_tiles)
        output = []
        for character in self.word_solution:
            if character.isalnum():
                output.append(next(selected, "_"))
            else:
                output.append(character)
        return "".join(output)

    def select_letter(self, tile_index):
        if self.app.answered or tile_index >= len(self.letter_buttons):
            return
        if len(self.selected_tiles) >= sum(character.isalnum() for character in self.word_solution):
            return
        button = self.letter_buttons[tile_index]
        if button.disabled:
            return
        character = self.letter_tokens[tile_index]
        self.selected_tiles.append((tile_index, character))
        button.disabled = True
        button.opacity = 0.4
        self.answer_preview.text = self._masked_word()
        self.backspace_button.disabled = False
        self.submit_button.disabled = len(self.selected_tiles) != sum(character.isalnum() for character in self.word_solution)
        pulse_widget(self.answer_preview)

    def undo_letter(self):
        if not self.selected_tiles or self.app.answered:
            return
        tile_index, _character = self.selected_tiles.pop()
        self.letter_buttons[tile_index].disabled = False
        self.letter_buttons[tile_index].opacity = 1
        self.answer_preview.text = self._masked_word()
        self.submit_button.disabled = True
        self.backspace_button.disabled = not self.selected_tiles

    def clear_letters(self):
        if self.app.answered:
            return
        self.selected_tiles.clear()
        for button in self.letter_buttons:
            button.disabled = False
            button.opacity = 1
        self.answer_preview.text = self._masked_word()
        self.submit_button.disabled = True
        self.backspace_button.disabled = True

    def _tick(self, _dt):
        if self.app.answered:
            return False
        self.app.time_left = max(0, self.app.time_left - 1)
        self._update_timer_label()
        if self.app.time_left == 0:
            self.app.answer(None)
            return False
        return True

    def _update_timer_label(self):
        self.timer_label.text = f"00:{self.app.time_left:02d}"
        self.timer_label.color = rgba("red" if self.app.time_left <= 5 else "yellow")

    def show_feedback(self, selected, correct, points):
        self.stop_timer()
        is_correct = normalize_answer(selected) == normalize_answer(correct) if self.app.mode == "words" else selected == correct
        for option, button in self.answer_buttons.items():
            button.disabled = True
            if option == correct:
                button.set_fill("green")
            elif option == selected:
                button.set_fill("red")
            else:
                button.set_fill("surface")
        for button in self.letter_buttons:
            button.disabled = True
        if self.backspace_button is not None:
            self.backspace_button.disabled = True
        if self.answer_preview is not None:
            self.answer_preview.color = rgba("mint" if is_correct else "coral")
        if self.submit_button is not None:
            self.submit_button.disabled = True
        if is_correct:
            self.feedback.text = f"Correct! +{points} points"
            self.feedback.color = rgba("mint")
        elif selected is None:
            self.feedback.text = f"Time's up. Answer: {correct}"
            self.feedback.color = rgba("yellow")
        else:
            self.feedback.text = f"The answer was {correct}"
            self.feedback.color = rgba("coral")
        self.next_button.disabled = False
        self.next_button.opacity = 1
        pulse_widget(self.feedback)
        if is_correct and self.app.mode == "classic" and correct in self.answer_buttons:
            pulse_widget(self.answer_buttons[correct])
        if self.app.current_index == len(self.app.questions) - 1:
            self.next_button.text = "SEE RESULTS"


class ResultsScreen(Screen):
    def __init__(self, app, **kwargs):
        super().__init__(**kwargs)
        self.app = app

    def show_result(self):
        self.clear_widgets()
        total = len(self.app.questions)
        ratio = self.app.correct_count / total if total else 0
        if ratio == 1:
            reaction, message, accent = "🏆", "PERFECT ROUND", "yellow"
        elif ratio >= 0.7:
            reaction, message, accent = "🎉", "GREAT WORK", "mint"
        elif ratio >= 0.4:
            reaction, message, accent = "👏", "NICE PROGRESS", "tech"
        else:
            reaction, message, accent = "📚", "READY FOR A REMATCH?", "coral"
        layout = BoxLayout(orientation="vertical", padding=dp(22), spacing=dp(12))
        layout.add_widget(Widget())
        layout.add_widget(label(reaction, size=62, height=90, halign="center"))
        layout.add_widget(label(message, size=22, color=accent, bold=True, height=42, halign="center"))
        mode_title = "WORD RUN" if self.app.mode == "words" else "CLASSIC"
        layout.add_widget(label(f"{self.app.stage_name}  ·  {self.app.difficulty}  ·  {mode_title}", size=14, color="muted", height=32, halign="center"))
        score_panel = Surface(orientation="vertical", padding=dp(16), spacing=dp(4), size_hint_y=None, height=dp(136))
        score_value = label(f"{self.app.score}", size=38, color="yellow", bold=True, height=58, halign="center")
        score_panel.add_widget(score_value)
        score_panel.add_widget(label(f"{self.app.correct_count} of {total} correct", size=15, height=30, halign="center"))
        layout.add_widget(score_panel)
        layout.add_widget(Widget())
        replay = GameButton(text="PLAY AGAIN", fill="mint", font_size=15, size_hint_y=None, height=dp(54))
        replay.bind(on_release=lambda *_: self.app.start_quiz(self.app.difficulty, self.app.mode))
        layout.add_widget(replay)
        home = GameButton(text="CHOOSE A TOPIC", fill="surface_light", font_size=14, size_hint_y=None, height=dp(50))
        home.bind(on_release=lambda *_: self.app.open_home())
        layout.add_widget(home)
        board = GameButton(text="LOCAL LEADERBOARD", fill="yellow", font_size=14, size_hint_y=None, height=dp(50))
        board.color = rgba("background")
        board.bind(on_release=lambda *_: self.app.open_leaderboard())
        layout.add_widget(board)
        layout.add_widget(Widget())
        self.add_widget(layout)
        reveal_widgets([score_panel, replay, home, board], stagger=0.08, duration=0.28)
        Clock.schedule_once(lambda _dt: pulse_widget(score_value), 0.16)


class LeaderboardScreen(Screen):
    def __init__(self, app, **kwargs):
        super().__init__(**kwargs)
        self.app = app

    def show_scores(self):
        self.clear_widgets()
        layout = BoxLayout(orientation="vertical", padding=dp(18), spacing=dp(8))
        layout.add_widget(header("LOCAL LEADERBOARD", self.app.open_home))
        scroll, content = scroll_column(padding=0, spacing=8)
        content.add_widget(label("YOUR BEST ROUNDS", size=12, color="yellow", bold=True, height=34))
        scores = sorted(self.app.stats["scores"], key=lambda item: item["score"], reverse=True)[:20]
        if not scores:
            content.add_widget(label("No rounds yet. Your first score will land here.", size=14, color="muted", height=60))
        score_rows = []
        for place, entry in enumerate(scores, 1):
            row = Surface(orientation="horizontal", padding=(dp(12), dp(6)), spacing=dp(10), size_hint_y=None, height=dp(66))
            row.add_widget(label(f"{place:02d}", size=14, color="yellow", bold=True, height=50, size_hint_x=None, width=dp(34)))
            detail = BoxLayout(orientation="vertical", spacing=dp(1))
            detail.add_widget(label(f"{entry['stage']}  ·  {entry['difficulty']}", size=14, bold=True, height=27))
            mode_name = "Word completion" if entry.get("mode") == "words" else "Classic"
            detail.add_widget(label(f"{mode_name}  ·  {entry['correct']}/{entry['total']} correct", size=11, color="muted", height=21))
            row.add_widget(detail)
            row.add_widget(label(str(entry["score"]), size=17, color="mint", bold=True, height=50, size_hint_x=None, width=dp(56), halign="right"))
            content.add_widget(row)
            score_rows.append(row)
        layout.add_widget(scroll)
        self.add_widget(layout)
        reveal_widgets(score_rows, stagger=0.025, duration=0.18)


class QuizClubApp(App):
    def build(self):
        self.title = "Quiz Club"
        if platform != "android":
            Window.size = (360, 720)
        Window.clearcolor = rgba("background")
        self.store = JsonStore(os.path.join(self.user_data_dir, "player_scores.json"))
        self.accounts = self._load_accounts()
        self.current_user = None
        self.profile_name = "Guest"
        self.stats = self._load_guest_stats()
        self.stage_name = None
        self.difficulty = None
        self.mode = "classic"
        self.questions = []
        self.current_index = 0
        self.score = 0
        self.correct_count = 0
        self.time_left = 0
        self.answered = False
        self.manager = ScreenManager(transition=FadeTransition(duration=0.16))
        self.account_screen = AccountScreen(self, name="account")
        self.home_screen = HomeScreen(self, name="home")
        self.difficulty_screen = DifficultyScreen(self, name="difficulty")
        self.question_screen = QuestionScreen(self, name="question")
        self.results_screen = ResultsScreen(self, name="results")
        self.leaderboard_screen = LeaderboardScreen(self, name="leaderboard")
        for screen in (self.account_screen, self.home_screen, self.difficulty_screen, self.question_screen, self.results_screen, self.leaderboard_screen):
            self.manager.add_widget(screen)
        self.manager.current = "account"
        Window.bind(on_keyboard=self._on_keyboard)
        return self.manager

    @staticmethod
    def _empty_stats():
        return {"games": 0, "bests": {}, "scores": []}

    def _load_accounts(self):
        if not self.store.exists("accounts"):
            return {}
        return self.store.get("accounts").get("users", {})

    def _load_guest_stats(self):
        storage_key = "guest" if self.store.exists("guest") else "player"
        if not self.store.exists(storage_key):
            return self._empty_stats()
        saved = self.store.get(storage_key)
        return {"games": saved.get("games", 0), "bests": saved.get("bests", {}), "scores": saved.get("scores", [])}

    def _save_accounts(self):
        self.store.put("accounts", users=self.accounts)

    def _save_stats(self):
        if self.current_user is None:
            self.store.put("guest", **self.stats)
        else:
            self.accounts[self.current_user]["stats"] = self.stats
            self._save_accounts()

    def _activate_account(self, username_key):
        account = self.accounts[username_key]
        account.setdefault("stats", self._empty_stats())
        self.current_user = username_key
        self.profile_name = account["username"]
        self.stats = account["stats"]
        self.account_screen.clear_form()
        self.home_screen.refresh_stats()
        self.manager.current = "home"

    def sign_in(self, username, password):
        username_key = username.strip().casefold()
        account = self.accounts.get(username_key)
        if account is None:
            self.account_screen.set_message("No account found. Create one or continue as guest.")
            return
        salt = bytes.fromhex(account["salt"])
        candidate = password_digest(password, salt)
        if not hmac.compare_digest(candidate, account["password_hash"]):
            self.account_screen.set_message("That password does not match this account.")
            return
        self._activate_account(username_key)

    def create_account(self, username, password):
        display_name = username.strip()
        username_key = display_name.casefold()
        if len(display_name) < 3 or len(display_name) > 20:
            self.account_screen.set_message("Username must be 3 to 20 characters.")
            return
        if not all(character.isalnum() or character in "_-" for character in display_name):
            self.account_screen.set_message("Use letters, numbers, underscores, or hyphens only.")
            return
        if len(password) < 6:
            self.account_screen.set_message("Choose a password with at least 6 characters.")
            return
        if username_key in self.accounts:
            self.account_screen.set_message("That username is already taken.")
            return
        salt = secrets.token_bytes(16)
        self.accounts[username_key] = {
            "username": display_name,
            "salt": salt.hex(),
            "password_hash": password_digest(password, salt),
            "stats": self._empty_stats(),
        }
        self._save_accounts()
        self._activate_account(username_key)

    def play_as_guest(self):
        self.current_user = None
        self.profile_name = "Guest"
        self.stats = self._load_guest_stats()
        self.account_screen.clear_form()
        self.home_screen.refresh_stats()
        self.manager.current = "home"

    def open_account(self):
        self.question_screen.stop_timer()
        self.account_screen.clear_form()
        self.manager.current = "account"

    def open_home(self):
        self.question_screen.stop_timer()
        self.home_screen.refresh_stats()
        self.manager.current = "home"

    def open_difficulty(self, stage_name):
        self.stage_name = stage_name
        self.difficulty_screen.show_stage(stage_name)
        self.manager.current = "difficulty"

    def start_quiz(self, difficulty, mode=None):
        self.difficulty = difficulty
        if mode is not None:
            self.mode = mode
        pool = STAGES[self.stage_name]["questions"]
        self.questions = random.sample(pool, k=len(pool))
        self.current_index = 0
        self.score = 0
        self.correct_count = 0
        self.time_left = DIFFICULTIES[difficulty]["time"]
        self.answered = False
        self.manager.current = "question"
        self.question_screen.show_question()

    def answer(self, selected):
        if self.answered:
            return
        self.answered = True
        correct = self.questions[self.current_index]["a"]
        is_correct = normalize_answer(selected) == normalize_answer(correct) if self.mode == "words" else selected == correct
        points = 0
        if is_correct:
            self.correct_count += 1
            points = 10 * DIFFICULTIES[self.difficulty]["multiplier"] + self.time_left
            self.score += points
        self.question_screen.show_feedback(selected, correct, points)

    def next_question(self):
        self.current_index += 1
        if self.current_index >= len(self.questions):
            self.finish_quiz()
            return
        self.time_left = DIFFICULTIES[self.difficulty]["time"]
        self.question_screen.show_question()

    def finish_quiz(self):
        self.question_screen.stop_timer()
        self.stats["games"] += 1
        self.stats["bests"][self.stage_name] = max(self.score, self.stats["bests"].get(self.stage_name, 0))
        self.stats["scores"].append({
            "stage": self.stage_name,
            "difficulty": self.difficulty,
            "mode": self.mode,
            "score": self.score,
            "correct": self.correct_count,
            "total": len(self.questions),
            "date": datetime.now().astimezone().isoformat(timespec="minutes"),
        })
        self.stats["scores"] = sorted(self.stats["scores"], key=lambda item: item["score"], reverse=True)[:50]
        self._save_stats()
        self.results_screen.show_result()
        self.manager.current = "results"

    def open_leaderboard(self):
        self.question_screen.stop_timer()
        self.leaderboard_screen.show_scores()
        self.manager.current = "leaderboard"

    def _on_keyboard(self, _window, key, *_args):
        if key == 27 and self.manager.current != "home":
            self.open_home()
            return True
        return False


if __name__ == "__main__":
    QuizClubApp().run()