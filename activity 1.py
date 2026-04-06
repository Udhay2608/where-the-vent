from tkinter import*
window=Tk()
window.title("Event Handler")
window.geomtery("100x100")
def handle_keypress(event):
    """print the character assoictaed with the keyptess"""
    print(event.char)
window.bind("<Key>", handle_keypress)
def handle_click(event):
    print("\nThe button was presssed")

button=Button(text="click me")
button.pack()
button.bind("<Button-1",handle_click)
window.mainloop