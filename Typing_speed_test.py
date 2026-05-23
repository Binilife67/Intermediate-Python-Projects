import sys
import random
import time

from PyQt5.QtWidgets import (
    QApplication,
    QWidget,
    QLabel,
    QTextEdit,
    QPushButton,
    QVBoxLayout,
    QHBoxLayout,
    QComboBox,
    QProgressBar
)

from PyQt5.QtCore import Qt, QTimer
from PyQt5.QtGui import QFont


class TypingChallenge(QWidget):

    def __init__(self):
        super().__init__()

        self.setWindowTitle("Typing Speed Challenge")
        self.setGeometry(180, 70, 1100, 760)

        self.started = False
        self.finished = False
        self.start_time = 0

        self.levels = {

            "Simple": [
                "The little boy walked slowly through the quiet street during sunset.",
                "Python programming becomes easier when students practice every single day.",
                "A beautiful bird landed gently near the garden early this morning.",
                "Typing carefully improves both speed and accuracy over long periods.",
                "The young student completed his homework before eating dinner tonight.",
                "Technology continues changing the way people communicate around the world.",
                "A calm breeze moved softly across the peaceful lake at night."
            ],

            "Medium": [
                """Technology has transformed communication across the world in many different ways. 
                Students now learn faster through digital platforms and online educational resources. 
                People spend hours every day interacting with social media and modern applications.""",

                """Programming requires patience consistency and the willingness to solve difficult problems. 
                Many developers improve their skills by building projects and experimenting with new ideas. 
                Learning from mistakes is an important part of becoming a strong programmer.""",

                """Artificial intelligence continues influencing industries such as healthcare education and business. 
                Companies are investing heavily in automation systems and advanced machine learning technologies. 
                Experts believe innovation will continue accelerating rapidly over the next decade.""",

                """The athlete trained every morning before sunrise in preparation for the competition. 
                Discipline and consistency helped him improve both physical strength and mental focus. 
                His determination inspired many younger students within the sports academy.""",

                """Time management is one of the most valuable skills for successful students today. 
                Organizing tasks properly reduces stress and increases productivity throughout the week. 
                Small daily improvements eventually lead to significant long term achievements.""",

                """Cybersecurity awareness is becoming increasingly important in modern digital environments. 
                Users are encouraged to protect their accounts with strong passwords and secure systems. 
                Online privacy remains a major concern for millions of internet users worldwide.""",

                """Scientific discoveries have continuously improved transportation communication and medicine. 
                Researchers work tirelessly to develop innovative solutions for global challenges and crises. 
                Collaboration between scientists often leads to groundbreaking technological advancements."""
            ],

            "Hard": [
                """Cybersecurity professionals constantly monitor sophisticated digital infrastructures because malicious attackers continuously attempt exploiting vulnerabilities within highly interconnected systems. 
                Organizations invest heavily in encryption technologies advanced authentication mechanisms and intelligent monitoring solutions to prevent catastrophic security breaches. 
                Modern businesses rely on resilient networks capable of defending sensitive information against increasingly unpredictable cyber threats. 
                Developers and analysts frequently collaborate in order to strengthen application security and improve defensive architectures. 
                The growing dependence on digital platforms has significantly increased the importance of cybersecurity awareness worldwide.""",

                """Climate researchers continue gathering atmospheric and environmental data to better understand the accelerating impact of global warming on ecosystems and human civilization. 
                Rising temperatures melting glaciers and severe weather patterns have become increasingly concerning for scientists and policymakers around the world. 
                Governments and environmental organizations are investing in renewable energy technologies to reduce harmful carbon emissions. 
                Public awareness campaigns encourage individuals to adopt sustainable habits and environmentally responsible lifestyles. 
                Long term ecological stability depends on collective international cooperation and scientific innovation.""",

                """Building scalable software applications requires exceptional analytical thinking strategic planning and advanced debugging capabilities under significant pressure. 
                Software engineers must carefully balance system performance maintainability reliability and security while developing enterprise level infrastructures. 
                Even minor programming mistakes can potentially create widespread failures across large distributed systems and online services. 
                Teams often spend months optimizing architectures to improve responsiveness efficiency and user experience. 
                Successful development environments depend heavily on communication collaboration and disciplined problem solving approaches.""",

                """Economic instability can influence employment opportunities international trade financial markets and consumer confidence simultaneously across multiple regions. 
                Investors carefully analyze inflation rates political developments and industrial growth patterns before making critical decisions regarding long term investments. 
                Sudden economic disruptions frequently affect ordinary citizens through rising costs reduced salaries and increasing unemployment rates. 
                Governments attempt stabilizing national economies through fiscal policies taxation reforms and strategic international partnerships. 
                Economists continue researching sustainable solutions capable of reducing future financial crises and economic uncertainty.""",

                """Advanced mathematics encourages abstract reasoning logical analysis and highly disciplined intellectual problem solving abilities. 
                Students studying complex mathematical concepts often develop stronger critical thinking skills and improved analytical precision. 
                Topics such as calculus linear algebra and probability theory play essential roles within engineering physics and computer science disciplines. 
                Many scientific discoveries and technological advancements depend heavily on sophisticated mathematical modeling techniques. 
                Consistent practice and conceptual understanding remain essential for mastering difficult mathematical theories.""",

                """Artificial intelligence systems are rapidly evolving through advancements in neural networks natural language processing and machine learning algorithms. 
                Researchers continue developing increasingly sophisticated models capable of understanding complex human interactions and decision making patterns. 
                Ethical concerns regarding automation surveillance and algorithmic bias remain highly debated within technological communities worldwide. 
                Businesses utilize artificial intelligence to optimize productivity customer experiences and large scale data analysis operations. 
                The future influence of intelligent systems will likely reshape numerous industries and professional environments.""",

                """Scientific innovation has dramatically transformed medicine transportation communication and countless other aspects of modern civilization. 
                Researchers continuously investigate groundbreaking technologies capable of solving major global challenges and humanitarian crises. 
                Collaboration between international scientific communities often accelerates the discovery of revolutionary solutions and medical treatments. 
                Technological progress has significantly increased life expectancy productivity and global connectivity throughout recent decades. 
                Continuous experimentation curiosity and intellectual persistence remain fundamental driving forces behind scientific advancement."""
            ],

            "Impossible": [
                """The philosophical discourse surrounding artificial consciousness self awareness existential identity and ethical accountability continues provoking intense debate among neuroscientists cognitive researchers software engineers and theoretical philosophers worldwide. 
                Despite extraordinary advancements in computational intelligence humanity still lacks a universally accepted explanation regarding the precise origins of subjective conscious experience and autonomous cognition. 
                Certain scholars argue that sufficiently advanced artificial neural architectures may eventually replicate emotional reasoning self reflection and adaptive psychological behaviors previously considered exclusive to biological organisms. 
                Others remain deeply skeptical emphasizing that algorithmic simulation alone cannot authentically reproduce genuine consciousness intentionality or experiential awareness regardless of computational sophistication. 
                Simultaneously governments corporations and international institutions continue evaluating the societal implications of increasingly autonomous intelligent systems capable of influencing economic political educational and military infrastructures globally. 
                Ethical concerns involving surveillance privacy algorithmic discrimination misinformation and employment displacement have become significantly more prominent within contemporary technological discussions. 
                Researchers continue investigating interdisciplinary solutions combining neuroscience psychology philosophy linguistics and computer science in pursuit of a more comprehensive understanding regarding cognition and consciousness. 
                The eventual emergence of highly advanced artificial intelligence may fundamentally redefine humanity’s perception of intelligence morality creativity and even civilization itself.""",

                """Quantum mechanics remains one of the most intellectually demanding and conceptually counterintuitive scientific disciplines ever developed within the history of theoretical physics. 
                Phenomena such as quantum entanglement probabilistic uncertainty superposition wave function collapse and particle duality challenge traditional assumptions regarding objective physical reality and deterministic causality. 
                Researchers conducting experiments within advanced quantum laboratories frequently observe behaviors that appear incompatible with ordinary human intuition and classical Newtonian frameworks. 
                Certain interpretations propose that particles exist within multiple probabilistic states simultaneously until observational measurement influences their apparent manifestation. 
                Additional theories speculate regarding parallel universes multidimensional cosmological structures and deeply interconnected quantum fields governing the fundamental architecture of existence itself. 
                The mathematical formalism underlying quantum mechanics involves extraordinarily sophisticated equations requiring advanced comprehension of linear algebra complex analysis tensor calculus and statistical modeling methodologies. 
                Modern technological innovations including quantum cryptography superconducting systems and quantum computational architectures rely heavily upon principles derived from these highly abstract physical theories. 
                Scientists continue pursuing unified theoretical frameworks capable of reconciling quantum mechanics with gravitational relativity in order to establish a comprehensive model describing the universe at every observable scale. 
                The unresolved mysteries within quantum physics continue inspiring profound philosophical scientific and metaphysical discussions regarding the nature of reality consciousness and existence. 
                Even among highly experienced physicists quantum theoretical interpretations frequently remain controversial uncertain and extraordinarily difficult to conceptualize completely."""
            ]
        }

        self.build_ui()
        self.load_text()

    def build_ui(self):

        self.setStyleSheet("""
            QWidget {
                background-color: #0f172a;
                color: white;
            }

            QLabel {
                color: white;
            }

            QTextEdit {
                background-color: #111827;
                border: 2px solid #334155;
                border-radius: 14px;
                padding: 14px;
                color: white;
            }

            QTextEdit:focus {
                border: 2px solid #3b82f6;
            }

            QPushButton {
                background-color: #2563eb;
                color: white;
                border: none;
                border-radius: 10px;
                padding: 8px;
                min-width: 160px;
                max-width: 160px;
                font-size: 13px;
                font-weight: bold;
            }

            QPushButton:hover {
                background-color: #3b82f6;
            }

            QComboBox {
                background-color: #111827;
                border: 2px solid #334155;
                border-radius: 10px;
                padding: 6px;
                min-width: 130px;
                max-width: 130px;
                color: white;
            }

            QComboBox:hover {
                border: 2px solid #60a5fa;
            }

            QProgressBar {
                background-color: #111827;
                border-radius: 8px;
                text-align: center;
                height: 22px;
                color: white;
            }

            QProgressBar::chunk {
                background-color: #22c55e;
                border-radius: 8px;
            }
        """)

        layout = QVBoxLayout()

        title = QLabel("Typing Speed Challenge")
        title.setFont(QFont("Arial", 28))
        title.setAlignment(Qt.AlignCenter)

        top = QHBoxLayout()

        level_text = QLabel("Difficulty")
        level_text.setFont(QFont("Arial", 12))

        self.level_box = QComboBox()
        self.level_box.addItems(self.levels.keys())
        self.level_box.currentTextChanged.connect(self.restart)

        top.addWidget(level_text)
        top.addWidget(self.level_box)
        top.addStretch()

        self.text_view = QLabel()
        self.text_view.setWordWrap(True)
        self.text_view.setFont(QFont("Consolas", 14))
        self.text_view.setStyleSheet("""
            background-color: #111827;
            border-radius: 16px;
            padding: 22px;
            line-height: 160%;
        """)

        self.input_box = QTextEdit()
        self.input_box.setFont(QFont("Consolas", 14))
        self.input_box.textChanged.connect(self.live_check)

        stats = QHBoxLayout()

        self.time_label = QLabel("Time: 0s")
        self.wpm_label = QLabel("WPM: 0")
        self.acc_label = QLabel("Accuracy: 100%")

        for x in [self.time_label, self.wpm_label, self.acc_label]:
            x.setFont(QFont("Arial", 12))

        stats.addWidget(self.time_label)
        stats.addStretch()
        stats.addWidget(self.wpm_label)
        stats.addStretch()
        stats.addWidget(self.acc_label)

        self.progress = QProgressBar()

        self.result = QLabel("")
        self.result.setAlignment(Qt.AlignCenter)
        self.result.setFont(QFont("Arial", 14))

        self.restart_btn = QPushButton("New Challenge")
        self.restart_btn.clicked.connect(self.restart)

        layout.addWidget(title)
        layout.addLayout(top)
        layout.addWidget(self.text_view)
        layout.addWidget(self.input_box)
        layout.addLayout(stats)
        layout.addWidget(self.progress)
        layout.addWidget(self.result)
        layout.addWidget(self.restart_btn)

        self.setLayout(layout)

        self.timer = QTimer()
        self.timer.timeout.connect(self.update_time)

    def load_text(self):
        level = self.level_box.currentText()
        self.current_text = random.choice(self.levels[level])
        self.text_view.setText(self.current_text)

    def update_time(self):
        if self.started and not self.finished:
            seconds = int(time.time() - self.start_time)
            self.time_label.setText(f"Time: {seconds}s")

    def colored_text(self, typed):
        result = ""

        for i, char in enumerate(self.current_text):

            if i < len(typed):

                if typed[i] == char:
                    result += f'<span style="color:#22c55e;">{char}</span>'
                else:
                    result += f'<span style="color:#ef4444;">{char}</span>'

            else:
                result += f'<span style="color:white;">{char}</span>'

        return result

    def live_check(self):
        typed = self.input_box.toPlainText()

        if typed and not self.started:
            self.started = True
            self.start_time = time.time()
            self.timer.start(100)

        self.text_view.setText(self.colored_text(typed))

        if not typed:
            self.progress.setValue(0)
            return
        correct = 0

        for i in range(min(len(typed), len(self.current_text))):
            if typed[i] == self.current_text[i]:
                correct += 1

        accuracy = (correct / len(self.current_text)) * 100
        elapsed = max(time.time() - self.start_time, 1)
        wpm = (len(typed.split()) / elapsed) * 60

        self.acc_label.setText(f"Accuracy: {accuracy:.1f}%")
        self.wpm_label.setText(f"WPM: {int(wpm)}")

        progress_value = int((len(typed) / len(self.current_text)) * 100)
        self.progress.setValue(min(progress_value, 100))

        if typed == self.current_text and not self.finished:
            self.finished = True
            self.timer.stop()
            final_time = time.time() - self.start_time

            if wpm < 25:
                msg = "Keep practicing consistently."
            elif wpm < 50:
                msg = "Very good typing performance."
            elif wpm < 80:
                msg = "Excellent speed and precision."
            else:
                msg = "Outstanding mastery achieved."

            self.result.setText(
                f"""
                Challenge Completed

                Final Speed: {int(wpm)} WPM
                Final Accuracy: {accuracy:.1f}%
                Total Time: {final_time:.1f} seconds

                {msg}
                """
            )

    def restart(self):
        self.started = False
        self.finished = False
        self.input_box.clear()
        self.result.clear()
        self.time_label.setText("Time: 0s")
        self.wpm_label.setText("WPM: 0")
        self.acc_label.setText("Accuracy: 100%")
        self.progress.setValue(0)
        self.timer.stop()
        self.load_text()


app = QApplication(sys.argv)
window = TypingChallenge()
window.show()

sys.exit(app.exec_())