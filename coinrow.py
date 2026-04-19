import tkinter as tk
from tkinter import messagebox
import random


class CoinRowGame:
    def __init__(self, root):
        self.root = root
        self.root.title("Coin Row Game - Minimax AI")
        self.root.geometry("700x700")
        self.root.configure(bg="#eef3f9")
        self.root.resizable(False, False)

        self.main_frame = tk.Frame(root, bg="#eef3f9")
        self.main_frame.pack(fill="both", expand=True)

        self.show_start_screen()

    def show_start_screen(self):
        self.clear_frame()

        tk.Label(
            self.main_frame,
            text="Coin Row Game",
            font=("Segoe UI", 28, "bold"),
            bg="#eef3f9",
            fg="#1f2d3d"
        ).pack(pady=(60, 10))

        tk.Label(
            self.main_frame,
            text="Pick coins from the left or right.\nThe AI uses Minimax to choose the best move.",
            font=("Segoe UI", 13),
            bg="#eef3f9",
            fg="#5b6575",
            justify="center"
        ).pack(pady=(0, 30))

        rules_box = tk.Frame(self.main_frame, bg="white")
        rules_box.pack(padx=60, pady=10)

        tk.Label(
            rules_box,
            text="Rules:\n• Pick only the leftmost or rightmost coin\n"
                 "• That value is added to your score\n"
                 "• When all coins are taken, higher score wins\n"
                 "• Starting player is randomized each game",
            font=("Segoe UI", 12),
            bg="white",
            fg="#2c3e50",
            justify="left",
            padx=30,
            pady=20
        ).pack()

        tk.Button(
            self.main_frame,
            text="Start Game",
            font=("Segoe UI", 13, "bold"),
            bg="#4f8cff",
            fg="white",
            activebackground="#3f78e0",
            activeforeground="white",
            relief="flat",
            width=16,
            height=2,
            cursor="hand2",
            command=self.start_game
        ).pack(pady=35)

    def start_game(self):
        self.reset_game()
        self.clear_frame()

        tk.Label(
            self.main_frame,
            text="Coin Row Game",
            font=("Segoe UI", 24, "bold"),
            bg="#eef3f9",
            fg="#1f2d3d"
        ).pack(pady=(15, 5))

        self.turn_label = tk.Label(
            self.main_frame,
            text="",
            font=("Segoe UI", 13, "bold"),
            bg="#eef3f9"
        )
        self.turn_label.pack(pady=(0, 10))

        self.first_label = tk.Label(
            self.main_frame,
            text="",
            font=("Segoe UI", 11),
            bg="#eef3f9",
            fg="#5b6575"
        )
        self.first_label.pack()

        self.score_frame = tk.Frame(self.main_frame, bg="#eef3f9")
        self.score_frame.pack(pady=10)

        self.user_score_box = tk.Label(
            self.score_frame,
            text="User\n0",
            font=("Segoe UI", 14, "bold"),
            bg="#e8f1ff",
            fg="#1f4fa3",
            width=12,
            height=3
        )
        self.user_score_box.grid(row=0, column=0, padx=15)

        self.ai_score_box = tk.Label(
            self.score_frame,
            text="AI\n0",
            font=("Segoe UI", 14, "bold"),
            bg="#fff1e6",
            fg="#b35a00",
            width=12,
            height=3
        )
        self.ai_score_box.grid(row=0, column=1, padx=15)

        self.card = tk.Frame(self.main_frame, bg="white")
        self.card.pack(padx=35, pady=20, fill="x")

        tk.Label(
            self.card,
            text="Available Coins",
            font=("Segoe UI", 14, "bold"),
            bg="white",
            fg="#243447"
        ).pack(pady=(20, 10))

        self.coins_frame = tk.Frame(self.card, bg="white")
        self.coins_frame.pack(pady=(0, 20))

        self.button_frame = tk.Frame(self.main_frame, bg="#eef3f9")
        self.button_frame.pack(pady=18)

        self.left_btn = tk.Button(
            self.button_frame,
            text="⬅ Pick Left",
            font=("Segoe UI", 12, "bold"),
            bg="#4f8cff",
            fg="white",
            activebackground="#3f78e0",
            activeforeground="white",
            relief="flat",
            width=14,
            height=2,
            cursor="hand2",
            command=lambda: self.user_move(True)
        )
        self.left_btn.grid(row=0, column=0, padx=12)

        self.right_btn = tk.Button(
            self.button_frame,
            text="Pick Right ➡",
            font=("Segoe UI", 12, "bold"),
            bg="#4f8cff",
            fg="white",
            activebackground="#3f78e0",
            activeforeground="white",
            relief="flat",
            width=14,
            height=2,
            cursor="hand2",
            command=lambda: self.user_move(False)
        )
        self.right_btn.grid(row=0, column=1, padx=12)

        bottom_frame = tk.Frame(self.main_frame, bg="#eef3f9")
        bottom_frame.pack(pady=10)

        tk.Button(
            bottom_frame,
            text="Restart",
            font=("Segoe UI", 11, "bold"),
            bg="#27ae60",
            fg="white",
            activebackground="#219150",
            activeforeground="white",
            relief="flat",
            width=12,
            cursor="hand2",
            command=self.start_game
        ).grid(row=0, column=0, padx=8)

        tk.Button(
            bottom_frame,
            text="Back",
            font=("Segoe UI", 11, "bold"),
            bg="#7f8c8d",
            fg="white",
            activebackground="#6c7a7a",
            activeforeground="white",
            relief="flat",
            width=12,
            cursor="hand2",
            command=self.show_start_screen
        ).grid(row=0, column=1, padx=8)

        self.update_ui()

        if self.turn == "AI":
            self.root.after(700, self.ai_move)

    def reset_game(self):
        self.coins = [random.randint(1, 9) for _ in range(6)]
        self.user_score = 0
        self.ai_score = 0
        self.turn = random.choice(["USER", "AI"])   # randomized start
        self.first_player = self.turn
        self.game_over = False

    def update_ui(self):
        for widget in self.coins_frame.winfo_children():
            widget.destroy()

        for i, value in enumerate(self.coins):
            bg = "#d6e8ff" if i == 0 else "#ffe6cc" if i == len(self.coins) - 1 else "#f7f9fc"
            border = "#4f8cff" if i == 0 or i == len(self.coins) - 1 else "#d0d7e2"

            outer = tk.Frame(self.coins_frame, bg=border, padx=2, pady=2)
            outer.pack(side="left", padx=8, pady=8)

            tk.Label(
                outer,
                text=str(value),
                font=("Segoe UI", 18, "bold"),
                bg=bg,
                fg="#243447",
                width=3,
                padx=12,
                pady=12
            ).pack()

        self.user_score_box.config(text=f"User\n{self.user_score}")
        self.ai_score_box.config(text=f"AI\n{self.ai_score}")
        self.first_label.config(text=f"Starting player this round: {self.first_player}")

        if self.game_over:
            self.left_btn.config(state="disabled", bg="#b8c2cc")
            self.right_btn.config(state="disabled", bg="#b8c2cc")

            if self.user_score > self.ai_score:
                self.turn_label.config(text="Game Over - You Win!", fg="#1e8449")
            elif self.ai_score > self.user_score:
                self.turn_label.config(text="Game Over - AI Wins!", fg="#c0392b")
            else:
                self.turn_label.config(text="Game Over - It's a Draw!", fg="#8e44ad")
        else:
            self.left_btn.config(state="normal" if self.turn == "USER" else "disabled",
                                 bg="#4f8cff" if self.turn == "USER" else "#b8c2cc")
            self.right_btn.config(state="normal" if self.turn == "USER" else "disabled",
                                  bg="#4f8cff" if self.turn == "USER" else "#b8c2cc")

            if self.turn == "USER":
                self.turn_label.config(text="Your Turn", fg="#1f4fa3")
            else:
                self.turn_label.config(text="AI is thinking...", fg="#b35a00")

    def user_move(self, pick_left):
        if self.game_over or self.turn != "USER":
            return

        value = self.coins.pop(0) if pick_left else self.coins.pop()
        self.user_score += value

        if not self.coins:
            self.end_game()
            return

        self.turn = "AI"
        self.update_ui()
        self.root.after(700, self.ai_move)

    def ai_move(self):
        if self.game_over or self.turn != "AI":
            return

        _, move = self.minimax(self.coins, True)

        if move == "L":
            value = self.coins.pop(0)
        else:
            value = self.coins.pop()

        self.ai_score += value

        if not self.coins:
            self.end_game()
            return

        self.turn = "USER"
        self.update_ui()

    def end_game(self):
        self.game_over = True
        self.update_ui()

        if self.user_score > self.ai_score:
            messagebox.showinfo("Result", "You win!")
        elif self.ai_score > self.user_score:
            messagebox.showinfo("Result", "AI wins!")
        else:
            messagebox.showinfo("Result", "It's a draw!")

    # Fair minimax: returns best possible score difference (AI - USER)
    def minimax(self, coins, ai_turn):
        if not coins:
            return 0, None

        if ai_turn:
            left_score, _ = self.minimax(coins[1:], False)
            right_score, _ = self.minimax(coins[:-1], False)

            left_score += coins[0]
            right_score += coins[-1]

            if left_score > right_score:
                return left_score, "L"
            elif right_score > left_score:
                return right_score, "R"
            else:
                return left_score, random.choice(["L", "R"])
        else:
            left_score, _ = self.minimax(coins[1:], True)
            right_score, _ = self.minimax(coins[:-1], True)

            left_score -= coins[0]
            right_score -= coins[-1]

            if left_score < right_score:
                return left_score, "L"
            elif right_score < left_score:
                return right_score, "R"
            else:
                return left_score, random.choice(["L", "R"])

    def clear_frame(self):
        for widget in self.main_frame.winfo_children():
            widget.destroy()


if __name__ == "__main__":
    root = tk.Tk()
    app = CoinRowGame(root)
    root.mainloop()