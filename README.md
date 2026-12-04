# 🧩 Sokoban-Remake 🧩

- A game project inspired by the [Sokoban collection](https://en.wikipedia.org/wiki/Sokoban). I hope you enjoy my project!

## ❓ What is Sokoban?

- Sokoban is a puzzle game first created in 1981 by [Hiroyuki Imabayashi](https://sokoban.fandom.com/wiki/Hiroyuki_Imabayashi). Sokoban means "Warehouse Keeper." It takes place in a warehouse where your objective is to push boxes onto designated locations called goals.

## 💡 About

- Sokoban: Remake is a project made possible by my interest in the Sokoban puzzle genre.
- This project is written in Python using Pygame and is currently available for desktop.

## 🎮 Controls

> WASD or Arrow Keys = Movement  
> E = Reset  
> Q = Terminate the level

## 📋 To-Do List

- [ ] Make a mobile version using `kivy`
- [ ] Implement Random mode (Shuffled levels)
- [ ] Implement Hardcore mode (If you reset, you're sent back to the beginning)
- [ ] Implement Re-imagined mode (Base Sokoban with additional rules)
- [ ] Implement Speedrun mode (Classic, Hardcore, and Re-imagined levels shuffled together with a timer)
- [ ] Add sound effects
- [ ] Improve the UI
- [ ] Improve the title screen

## 🌳 Project Layout
```
sokoban_files/
│
├── assets/
│   ├── icon/
│   ├── player_sprites/
│   │   └── miguel/
│   └── sprites/
│
├── levels/
│   ├── level_structures.py
│   ├── __init__.py
│   └── __pycache__/
│
├── src/
│   ├── assets.py
│   ├── constants.py
│   ├── game_logic.py
│   ├── image_loader.py
│   ├── level_gen.py
│   ├── level_upd.py
│   ├── user_choices.py
│   ├── __init__.py
│   │
│   └── level_modes/
│       └── classic.py
│
├── main.py
└── README.md
```
