# 🎲 UNO Lite (Python CLI)

A simple and fun UNO-style card game built entirely in Python.  
Play against the computer directly in your terminal — match colors or values, use Skip, Reverse, Draw Two, and Wild cards strategically, and be the first to empty your hand!

No external database needed — everything runs locally using Python lists.

---

## 🎯 Overview
This project recreates a CLI version of the classic UNO card game.

You draw cards, play valid moves, manage wild cards, and challenge a computer opponent that follows real UNO rules.

**Perfect for:**
- Python beginners  
- College mini-projects  
- Logic practice  
- Simple game development demos  

---

## 🎮 Features
- Full UNO mechanics:
  - Color & number matching  
  - Skip  
  - Reverse  
  - Draw Two  
  - Wild Colourchanger  
  - Wild Draw Four  
- Computer opponent with automated logic  
- Auto reshuffling when deck becomes empty  
- Clean terminal-based interface  
- No external dependencies  

---

## 🚀 How to Run
1. Clone this repository:
   ```bash
   git clone https://github.com/artemis-rv/UNO-cli.git
   cd UNO-cli

2. Run the game
python uno.py

---

## 📂 Project Structure
.
├── uno.py         
├── README.md      
├── LICENSE        
└── .gitignore     

---

## 📝 How to Play

- You and the computer each start with 7 cards.
- You may play a card if it matches the color OR the value/action of the top card.
- Wild cards can be played at any time.
- Draw Two and Draw Four make the opponent draw cards.
- Skip and Reverse apply their usual UNO effects.
- If no card can be played, you automatically draw one.
- The first player with zero cards wins the match.

---

## 🤝 Contributing

Contributions are welcome! You can help by:
- Improving AI
- Adding color/TUI enhancements
- Implementing multiplayer
- Adding a GUI version

Fork → Edit → Pull Request.
