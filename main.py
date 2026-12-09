from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button
from kivy.core.window import Window

Window.clearcolor = (0.08, 0.12, 0.16, 1)

QUESTIONS = [
    {
        "topic": "TOPIC 1: CHEMISTRY OF LIFE",
        "note": "Carbohydrates are made of Carbon, Hydrogen, and Oxygen, and are the main source of energy.",
        "question": "1. Which organic compound is the body's main source of energy?",
        "answers": ["carbohydrate", "carbohydrates"],
        "display_answer": "carbohydrates"
    },
    {
        "topic": "TOPIC 1: CHEMISTRY OF LIFE",
        "note": "Proteins are made of amino acids and are needed for growth and tissue repair.",
        "question": "2. What are the building blocks (monomers) of proteins?",
        "answers": ["amino acid", "amino acids"],
        "display_answer": "amino acids"
    },
    {
        "topic": "TOPIC 2: ENZYMES",
        "note": "Enzymes are biological catalysts made of protein that speed up chemical reactions without being used up.",
        "question": "3. Which organic compound are all enzymes made of?",
        "answers": ["protein", "proteins"],
        "display_answer": "protein"
    },
    {
        "topic": "TOPIC 3: CELL ORGANELLES",
        "note": "Mitochondria release energy during cellular respiration.",
        "question": "4. Which organelle is known as the powerhouse of the cell?",
        "answers": ["mitochondria", "mitochondrion"],
        "display_answer": "mitochondria"
    },
    {
        "topic": "TOPIC 3: CELL ORGANELLES",
        "note": "Chloroplasts contain chlorophyll to absorb sunlight for photosynthesis.",
        "question": "5. Which organelle is responsible for photosynthesis in plant cells?",
        "answers": ["chloroplast", "chloroplasts"],
        "display_answer": "chloroplast"
    },
    {
        "topic": "TOPIC 4: CELL DIVISION",
        "note": "Mitosis produces two genetically identical daughter cells for growth and repair.",
        "question": "6. Which type of cell division produces two identical daughter cells?",
        "answers": ["mitosis"],
        "display_answer": "mitosis"
    },
    {
        "topic": "TOPIC 5: PLANT TISSUES",
        "note": "Xylem transports water and mineral salts from the roots to the leaves, while Phloem transports food.",
        "question": "7. Which plant tissue transports water and mineral salts?",
        "answers": ["xylem"],
        "display_answer": "xylem"
    }
]

class LifeSciencesApp(App):
    def build(self):
        self.index = 0
        self.score = 0
        self.learner_name = ""
        self.answered = False

        self.layout = BoxLayout(orientation="vertical", padding=25, spacing=15)

        self.header = Label(
            text="Grade 10 Life Sciences",
            font_size="22sp",
            bold=True,
            color=(0.3, 0.85, 0.6, 1),
            size_hint_y=0.12
        )
        self.layout.add_widget(self.header)

        self.note_label = Label(
            text="Welcome! Enter your name below to start studying.",
            font_size="16sp",
            color=(0.85, 0.9, 0.95, 1),
            halign="center",
            valign="middle",
            size_hint_y=0.25
        )
        self.note_label.bind(size=self._update_text_width)
        self.layout.add_widget(self.note_label)

        self.question_label = Label(
            text="What is your name?",
            font_size="18sp",
            bold=True,
            color=(1, 1, 1, 1),
            halign="center",
            valign="middle",
            size_hint_y=0.22
        )
        self.question_label.bind(size=self._update_text_width)
        self.layout.add_widget(self.question_label)

        self.answer_input = TextInput(
            hint_text="Type here...",
            multiline=False,
            font_size="18sp",
            size_hint_y=0.12,
            padding=[15, 15]
        )
        self.layout.add_widget(self.answer_input)

        self.feedback_label = Label(
            text="",
            font_size="16sp",
            bold=True,
            halign="center",
            size_hint_y=0.14
        )
        self.feedback_label.bind(size=self._update_text_width)
        self.layout.add_widget(self.feedback_label)

        self.action_btn = Button(
            text="Start Quiz",
            font_size="18sp",
            bold=True,
            background_color=(0.2, 0.7, 0.45, 1),
            size_hint_y=0.15
        )
        self.action_btn.bind(on_press=self.handle_button)
        self.layout.add_widget(self.action_btn)

        return self.layout

    def _update_text_width(self, instance, value):
        instance.text_size = (instance.width - 20, None)

    def handle_button(self, instance):
        if self.learner_name == "":
            name = self.answer_input.text.strip()
            self.learner_name = name if name else "Learner"
            self.answer_input.text = ""
            self.load_question()
            return

        if self.index >= len(QUESTIONS):
            self.index = 0
            self.score = 0
            self.answered = False
            self.answer_input.disabled = False
            self.load_question()
            return

        if not self.answered:
            user_ans = self.answer_input.text.lower().strip("., ")
            if user_ans == "":
                self.feedback_label.color = (1, 0.8, 0.2, 1)
                self.feedback_label.text = "Please type an answer first!"
                return

            current = QUESTIONS[self.index]
            if user_ans in current["answers"]:
                self.score += 1
                self.feedback_label.color = (0.3, 0.95, 0.5, 1)
                self.feedback_label.text = "Correct!"
            else:
                self.feedback_label.color = (1, 0.4, 0.4, 1)
                self.feedback_label.text = f"Not quite! The answer is {current['display_answer']}."

            self.answered = True
            self.action_btn.text = "Next Question"
        else:
            self.index += 1
            self.answered = False
            self.answer_input.text = ""
            self.feedback_label.text = ""
            if self.index < len(QUESTIONS):
                self.load_question()
            else:
                self.show_final_score()

    def load_question(self):
        current = QUESTIONS[self.index]
        self.header.text = f"{current['topic']}  |  Score: {self.score}/{len(QUESTIONS)}"
        self.note_label.text = f"Study Note:\n{current['note']}"
        self.question_label.text = current["question"]
        self.action_btn.text = "Submit Answer"

    def show_final_score(self):
        self.header.text = "Quiz Complete!"
        self.note_label.text = f"Well done, {self.learner_name}!"
        self.question_label.text = f"Your final score is:\n{self.score} out of {len(QUESTIONS)}"
        self.answer_input.disabled = True
        self.feedback_label.text = "Share this app with your Grade 10 classmates!"
        self.feedback_label.color = (0.3, 0.85, 0.6, 1)
        self.action_btn.text = "Play Again"

if __name__ == "__main__":
    LifeSciencesApp().run()
