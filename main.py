
import tkinter as tk
from tkinter import messagebox

def reciept():
    f1price = int(entry1.get())
    f2price = int(entry2.get())
    f3price = int(entry3.get())
    totalcost = (f1price*6) + (f2price * 7) + (f3price * 10)
    finalcost = totalcost + 0.1*totalcost
    reciept_text.insert(tk.END,f"Pizza - 6 * {f1price} = ${f1price * 6} \n Burgers - 7 *{f2price} = ${f2price * 7} \n Hotdog - 10 * {f3price} = ${f3price * 10} \n ${totalcost}")


window = tk.Tk()
window.title("Resturaunt Menu")
window.geometry("400x600")



tk.Label(window, text = "Pizza - $6", bg = "pink").pack()

entry1 = tk.Entry(window, bg = "pink")
entry1.pack()


tk.Label(window, text = "Burger - 7$", bg = "pink").pack()
entry2 = tk.Entry(window, bg = "pink")
entry2.pack()


tk.Label(window, text = "Hotdog - 10$", bg = "pink").pack()
entry3 = tk.Entry(window, bg = "pink")
entry3.pack()

calc = tk.Button(window, text = "Show reciept", command=reciept).pack()

reciept_text = tk.Text(window, height = 10, width = 50)
reciept_text.pack()


window.mainloop()