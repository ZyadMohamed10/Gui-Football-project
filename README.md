# Football Manager GUI

A simple Python desktop application with a Tkinter graphical interface for recording football teams, players, and match results in one place.

## Problem

Keeping track of teams, squads, and results in scattered notes is error-prone. This app provides one small window — titled "Super League" — with dedicated screens for adding and reviewing each type of record.

## Features

- Add a team by name.
- Add a player with name, shirt number, position, and team.
- View the list of saved teams.
- View saved players with their position and team.
- Record a match result (for example, `2-1`) between two teams.
- View all recorded match results.

## Technologies

- Python 3
- Tkinter (Python standard library GUI toolkit)
- In-memory lists and dictionaries for storage — no database or external packages required

## How to Run

Make sure Python 3 with Tkinter is installed, then run:

```bash
python "Gui Football Project.py"
```

The main window opens with buttons for adding and showing teams, players, and match results.

## Notes

Data is kept in memory only, so teams, players, and results are cleared when the application is closed.
