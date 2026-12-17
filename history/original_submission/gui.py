import tkinter as tk
from assignment_full import Robot, GOAL, OBSTACLES
from navigator_robot import NavigatorRobot

messages = []            # 每次操作产生的提示


def show_message(msg):   # 接到 Robot 的 output 接口
    messages.append(msg)


robot = Robot(output=show_message)

root = tk.Tk()
root.title("Delivery Robot")

# ---------- 用 for loop 画 5x5 地图 ----------
cells = []
for i in range(5):               # i 是行（从上往下）
    row = []
    for j in range(5):           # j 是列（从左往右）
        cell = tk.Label(root, width=6, height=3, relief="ridge",
                        font=("Arial", 12, "bold"))
        cell.grid(row=i, column=j)
        row.append(cell)
    cells.append(row)

# 状态和提示
status_label = tk.Label(root, font=("Arial", 11), justify="left")
status_label.grid(row=5, column=0, columnspan=5, sticky="w", pady=5)

message_label = tk.Label(root, font=("Arial", 10), justify="left", fg="blue")
message_label.grid(row=6, column=0, columnspan=5, sticky="w")


def refresh():
    # 再用 for loop 更新每个格子
    for i in range(5):
        for j in range(5):
            x = j
            y = 4 - i            # 第 0 行在最上面，对应 y = 4
            if (x, y) == (robot.x, robot.y):
                cells[i][j].config(text="R", bg="yellow")
            elif (x, y) in OBSTACLES:
                cells[i][j].config(text="X", bg="gray")
            elif (x, y) == GOAL:
                cells[i][j].config(text="G", bg="lightgreen")
            else:
                cells[i][j].config(text="", bg="white")

    status_label.config(text=f"Position: ({robot.x},{robot.y})   "
                             f"Battery: {robot.battery}%   "
                             f"Moves: {robot.movement}   "
                             f"Recharges: {robot.recharges}")
    message_label.config(text="\n".join(messages))


def do(action):
    messages.clear()
    result = robot.move(action)
    if result == 1 or (robot.x, robot.y) == GOAL:
        if (robot.x, robot.y) == GOAL:
            show_message(f"You have successfully reached destination{GOAL}!")
        robot.show_summary()
        for b in buttons:
            b.config(state="disabled")
    refresh()


# ---------- 按钮 ----------
buttons = []
keys = ["w", "a", "s", "d", "c", "h", "q"]
frame = tk.Frame(root)
frame.grid(row=7, column=0, columnspan=5, pady=5)
for k in keys:
    b = tk.Button(frame, text=k.upper(), width=4,
                  command=lambda k=k: do(k))
    b.pack(side="left", padx=2)
    buttons.append(b)

# 键盘也能操作
root.bind("<Key>", lambda e: do(e.char.lower()) if e.char.lower() in keys else None)

show_message("Reach G at (4,4). Press H for help.")
refresh()
root.mainloop()