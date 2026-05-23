import sys
import random
from PyQt5.QtWidgets import QApplication, QWidget
from PyQt5.QtGui import QPainter, QColor, QFont
from PyQt5.QtCore import Qt, QTimer


class SnakeGame(QWidget):

    def __init__(self):
        super().__init__()
        self.setWindowTitle("Snake Game")
        self.setGeometry(200, 100, 600, 600)
        self.cell_size = 20
        self.width_cells = 30
        self.height_cells = 30
        self.timer = QTimer()
        self.timer.timeout.connect(self.update_game)
        self.start_game()

    def start_game(self):
        self.snake = [(10, 10), (9, 10), (8, 10)]
        self.direction = "RIGHT"
        self.score = 0
        self.game_over = False
        self.spawn_food()
        self.timer.start(100)

    def spawn_food(self):

        while True:
            x = random.randint(0, self.width_cells - 1)
            y = random.randint(0, self.height_cells - 1)

            if (x, y) not in self.snake:
                self.food = (x, y)
                break

    def update_game(self):

        if self.game_over:
            return

        head_x, head_y = self.snake[0]

        if self.direction == "UP":
            head_y -= 1

        elif self.direction == "DOWN":
            head_y += 1

        elif self.direction == "LEFT":
            head_x -= 1

        elif self.direction == "RIGHT":
            head_x += 1

        new_head = (head_x, head_y)

        if (
            head_x < 0 or
            head_x >= self.width_cells or
            head_y < 0 or
            head_y >= self.height_cells
        ):
            self.end_game()
            return

        if new_head in self.snake:
            self.end_game()
            return

        self.snake.insert(0, new_head)

        if new_head == self.food:
            self.score += 1
            self.spawn_food()

        else:
            self.snake.pop()

        self.update()

    def end_game(self):

        self.game_over = True
        self.timer.stop()
        self.update()

    def paintEvent(self, event):
        painter = QPainter(self)
        painter.fillRect(self.rect(), QColor(25, 25, 25))

        for i, part in enumerate(self.snake):

            x = part[0] * self.cell_size
            y = part[1] * self.cell_size

            if i == 0:
                painter.setBrush(QColor(0, 255, 100))
            else:
                painter.setBrush(QColor(0, 180, 70))

            painter.drawRect(
                x,
                y,
                self.cell_size,
                self.cell_size
            )

        painter.setBrush(QColor(255, 60, 60))

        painter.drawEllipse(
            self.food[0] * self.cell_size,
            self.food[1] * self.cell_size,
            self.cell_size,
            self.cell_size
        )

        painter.setPen(Qt.white)
        painter.setFont(QFont("Arial", 14))
        painter.drawText(
            10,
            25,
            f"Score: {self.score}"
        )

        if self.game_over:
            painter.setFont(QFont("Arial", 24))

            painter.drawText(
                self.rect(),
                Qt.AlignCenter,
                f"Game Over!\nScore: {self.score}\n\nPress SPACE to Restart"
            )

    def keyPressEvent(self, event):
        key = event.key()

        if key == Qt.Key_Up and self.direction != "DOWN":
            self.direction = "UP"

        elif key == Qt.Key_Down and self.direction != "UP":
            self.direction = "DOWN"

        elif key == Qt.Key_Left and self.direction != "RIGHT":
            self.direction = "LEFT"

        elif key == Qt.Key_Right and self.direction != "LEFT":
            self.direction = "RIGHT"

        elif key == Qt.Key_Space and self.game_over:
            self.start_game()


app = QApplication(sys.argv)
window = SnakeGame()
window.show()

sys.exit(app.exec_())