# Football Manager GUI Project

from tkinter import *

# القوائم الأساسية لتخزين البيانات

teams = []  # هخزن فيها أسماء الفرق
players = []  # هخزن فيها كل لاعب بشكل dict
matches = []  # هخزن فيها نتائج المباريات


# نافذة إضافة فريق جديد
def add_team_window():
    add_win = Toplevel(root)
    add_win.title("Add Team")
    add_win.geometry("1080x940")

    # label
    Label(add_win, text="Team Name:", font="Helvetica 12 bold").pack(pady=10)

    # entry
    team_entry = Entry(add_win, width=25)
    team_entry.pack()

    # function to save team
    def save_team():
        name = team_entry.get()
        if name != "":
            teams.append(name)  # تخزين الفريق
            team_entry.delete(0, END)

    # button
    Button(
        add_win,
        text="Save Team",
        font="Helvetica 10 bold",
        fg="light gray",
        bg="dark blue",
        command=save_team,
    ).pack(pady=10)


# نافذة إضافة لاعب
def add_player_window():
    addp = Toplevel(root)
    addp.title("Add Player")
    addp.geometry("1080x940")

    # اسم اللاعب
    Label(addp, text="Player Name:", font="Helvetica 12 bold").pack(pady=5)
    p_name = Entry(addp, width=30)
    p_name.pack()

    # رقم القميص
    Label(addp, text="Shirt Number:", font="Helvetica 12 bold").pack(pady=5)
    p_number = Entry(addp, width=30)
    p_number.pack()

    # المركز
    Label(addp, text="Position:", font="Helvetica 12 bold").pack(pady=5)
    p_pos = Entry(addp, width=30)
    p_pos.pack()

    # الفريق
    Label(addp, text="Team:", font="Helvetica 12 bold").pack(pady=5)
    p_team = Entry(addp, width=30)
    p_team.pack()

    # حفظ اللاعب
    def save_player():
        if p_name.get() != "" and p_team.get() != "":
            players.append(
                {
                    "name": p_name.get(),
                    "number": p_number.get(),
                    "pos": p_pos.get(),
                    "team": p_team.get(),
                }
            )
            p_name.delete(0, END)
            p_number.delete(0, END)
            p_pos.delete(0, END)
            p_team.delete(0, END)

    Button(
        addp,
        text="Save Player",
        fg="gold",
        bg="dark red",
        font="Helvetica 10 bold",
        command=save_player,
    ).pack(pady=10)


# نافذة عرض كل الفرق
def show_teams():
    st = Toplevel(root)
    st.title("Teams List")
    st.geometry("1080x940")

    Label(st, text="Teams:", font="Helvetica 14 bold").pack(pady=10)

    lst = Listbox(st, width=30, height=15)
    lst.pack()

    # عرض كل الفرق
    for t in teams:
        lst.insert(END, t)


# نافذة عرض كل اللاعبين
def show_players():
    sp = Toplevel(root)
    sp.title("Players List")
    sp.geometry("1080x940")

    Label(sp, text="Players:", font="Helvetica 14 bold").pack(pady=10)

    lst = Listbox(sp, width=60, height=20)
    lst.pack()

    # عرض بيانات اللاعب بالشكل المطلوب
    # Player ---- Position ---- Team
    for p in players:
        text = f"{p['name']}      |      {p['pos']}      |      {p['team']}"
        lst.insert(END, text)


# نافذة تسجيل مباراة
def match_window():
    mw = Toplevel(root)
    mw.title("Match Result")
    mw.geometry("1080x940")

    Label(mw, text="Team 1:", font="Helvetica 12 bold").pack(pady=5)
    t1 = Entry(mw, width=25)
    t1.pack()

    Label(mw, text="Team 2:", font="Helvetica 12 bold").pack(pady=5)
    t2 = Entry(mw, width=25)
    t2.pack()

    Label(mw, text="Result (e.g. 2-1):", font="Helvetica 12 bold").pack(pady=5)
    res = Entry(mw, width=25)
    res.pack()

    def save_match():
        if t1.get() != "" and t2.get() != "" and res.get() != "":
            matches.append(f"{t1.get()} vs {t2.get()}  |  {res.get()}")
            t1.delete(0, END)
            t2.delete(0, END)
            res.delete(0, END)

    Button(
        mw,
        text="Save Result",
        fg="light gray",
        bg="dark blue",
        font="Helvetica 10 bold",
        command=save_match,
    ).pack(pady=15)


# نافذة عرض نتائج المباريات
def show_matches():
    sm = Toplevel(root)
    sm.title("Matches Results")
    sm.geometry("1080x940")

    Label(sm, text="Matches:", font="Helvetica 14 bold").pack(pady=10)

    lst = Listbox(sm, width=50, height=20)
    lst.pack()

    for m in matches:
        lst.insert(END, m)


# الواجهة الرئيسية

root = Tk()
root.title("Super league")
root.geometry("1080x940")

title_frame = Frame(root)
title_frame.pack(pady=20)

Label(title_frame, text="Super ", font="Helvetica 16 bold", fg="dark red").pack(
    side="left"
)

Label(title_frame, text="League", font="Helvetica 16 bold", fg="dark blue").pack(
    side="left"
)

Button(
    root,
    text="Add Team",
    font="Helvetica 12 bold",
    width=20,
    fg="gold",
    bg="dark red",
    command=add_team_window,
).pack(pady=8)

Button(
    root,
    text="Add Player",
    font="Helvetica 12 bold",
    width=20,
    fg="light gray",
    bg="dark blue",
    command=add_player_window,
).pack(pady=8)

Button(
    root,
    text="Show Teams",
    font="Helvetica 12 bold",
    width=20,
    fg="gold",
    bg="dark red",
    command=show_teams,
).pack(pady=8)

Button(
    root,
    text="Show Players",
    font="Helvetica 12 bold",
    width=20,
    fg="light gray",
    bg="dark blue",
    command=show_players,
).pack(pady=8)

Button(
    root,
    text="Add Match Result",
    font="Helvetica 12 bold",
    width=20,
    fg="gold",
    bg="dark red",
    command=match_window,
).pack(pady=8)

Button(
    root,
    text="Show Matches",
    font="Helvetica 12 bold",
    width=20,
    fg="light gray",
    bg="dark blue",
    command=show_matches,
).pack(pady=8)

root.mainloop()
