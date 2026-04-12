<div align="center">

  <h1>🟩 Wordle CLI</h1>

  <p>
    A terminal-based <strong>Wordle clone</strong> built in Python.<br />
    Guess the hidden word in 6 tries — with color-coded feedback, real dictionary validation,
    and persistent stats that track your streak across sessions.
  </p>

  <p>
    <img src="https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python" />
    <img src="https://img.shields.io/badge/CLI-Terminal-black?style=for-the-badge&logo=gnometerminal&logoColor=white" alt="CLI" />
    <img src="https://img.shields.io/badge/colorama-✓-brightgreen?style=for-the-badge" alt="colorama" />
    <img src="https://img.shields.io/badge/pyenchant-✓-blue?style=for-the-badge" alt="pyenchant" />
  </p>

</div>

<br />

---

## 🎮 How to Play

1. Choose a word length — **4, 5, or 6 letters**
2. You have **6 tries** to guess the hidden word
3. After each guess, every letter is colored:

| Color | Meaning |
|-------|---------|
| 🟩 **Green** | Correct letter, correct position |
| 🟨 **Yellow** | Correct letter, wrong position |
| 🟥 **Red** | Letter not in the word |

Only real English words are accepted — invalid guesses don't cost a try.

---

## ✨ Features

* **🎨 Color Feedback:** Powered by `colorama` — green, yellow, and red highlighting directly in the terminal.
* **📖 Dictionary Validation:** Uses `pyenchant` to reject made-up words before they count as a guess.
* **📊 Persistent Stats:** Wins, games played, current streak, and max streak are saved to `stats.json` and survive between sessions.
* **📏 Variable Word Length:** Pick between 4, 5, or 6-letter words — each loaded from `words.json`.
* **🔁 Play Again Loop:** Keep playing without restarting the script — stats update after every round.

---

## 🧠 Under the Hood

### Color Feedback Logic
The result function handles duplicate letters correctly — it uses a frequency counter to avoid marking the same letter green and yellow at the same time:

```python
def return_result(correct_word, user_input):
    result = [""] * len(user_input)
    correct_counts = {}

    for char in correct_word:
        correct_counts[char] = correct_counts.get(char, 0) + 1

    # First pass: mark greens
    for i, ch in enumerate(user_input):
        if ch == correct_word[i]:
            result[i] = Fore.GREEN + ch
            correct_counts[ch] -= 1

    # Second pass: mark yellows and reds
    for i, ch in enumerate(user_input):
        if result[i] == "":
            if correct_counts.get(ch, 0) > 0:
                result[i] = Fore.YELLOW + ch
                correct_counts[ch] -= 1
            else:
                result[i] = Fore.RED + ch
```

### Persistent Stats
Stats are loaded from `stats.json` at startup and written back after every game — streaks reset on a loss, and the max streak is updated automatically:

```python
stats = load_stats()      # reads stats.json (or defaults to 0s)
# ... game logic ...
save_stats(stats)         # writes back after every round
```

---

## 📁 Project Structure

```
Wordle-CLI/
├── game.py           # Main game loop, feedback logic, stats handling
├── words.json        # Word lists grouped by length (4, 5, 6 letters)
├── stats.json        # Persistent stats — auto-generated on first run
├── requirements.txt  # Python dependencies
└── README.md
```

---

## 🚀 Getting Started

1. **Clone the repository:**
    ```bash
    git clone https://github.com/AndrewTechTips/Wordle-CLI.git
    cd Wordle-CLI
    ```

2. **Install dependencies:**
    ```bash
    pip install -r requirements.txt
    ```

    > ⚠️ `pyenchant` requires the **Enchant** C library. On most systems: `sudo apt install libenchant-2-dev` (Linux) or `brew install enchant` (macOS).

3. **Run the game:**
    ```bash
    python game.py
    ```

---

## 📬 Contact

* **LinkedIn:** [Andrei Condrea](https://www.linkedin.com/in/andrei-condrea-b32148346)
* **Email:** condrea.andrey777@gmail.com

<p align="center">
  <i>"Five letters. Six tries. No excuses." 🟩</i>
</p>