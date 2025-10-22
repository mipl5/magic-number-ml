import tkinter as tk
from magic_number import MagicNumber
from PIL import Image, ImageTk

magic_game = MagicNumber()
print(magic_game.magic_number)

root = tk.Tk()
root.title("Magic Number Game")
root.geometry("400x400+100+200")

success_pil_image = Image.open("success_image.png")
success_tk_image = ImageTk.PhotoImage(success_pil_image)
resized_success_pil_image = success_pil_image.resize((200, 200), Image.Resampling.LANCZOS)

hot_pil_image = Image.open("hot_image.png")
hot_tk_image = ImageTk.PhotoImage(hot_pil_image)
resized_hot_pil_image = hot_pil_image.resize((200, 200), Image.Resampling.LANCZOS)

cold_pil_image = Image.open("cold_image.png")
cold_tk_image = ImageTk.PhotoImage(cold_pil_image)
resized_cold_pil_image = cold_pil_image.resize((200, 200), Image.Resampling.LANCZOS)

success_tk_image = ImageTk.PhotoImage(resized_success_pil_image)
hot_tk_image = ImageTk.PhotoImage(resized_hot_pil_image)
cold_tk_image = ImageTk.PhotoImage(resized_cold_pil_image)

image_label = tk.Label(root)
image_label.pack(pady=10)

image_label.success_tk_image = success_tk_image

def on_submit():
    """Handles the button click event."""
    try:
        user_input = int(entry.get())
        result_code = magic_game.check(user_input)

        image_label.config(image='')
        
        if result_code == 0:
            result_label.config(text=f"Correct!")
            image_label.config(image=success_tk_image)
            entry.config(state='disabled')
            submit_button.config(state='disabled')
            # show restart button when the user wins
            restart_button.pack(pady=5)
        elif result_code == 1:
            image_label.config(image=hot_tk_image)
            result_label.config(text="Hot!")
        else:
            result_label.config(text="Cold!")
            image_label.config(image=cold_tk_image)

        entry.delete(0, tk.END)
    except ValueError:
        result_label.config(text="Error: Invalid input")

input_frame = tk.Frame(root)
input_frame.pack(pady=20)

label = tk.Label(input_frame, text="Enter your number:")
label.pack(pady=5)

entry = tk.Entry(input_frame, width=30)
entry.pack(pady=5)

submit_button = tk.Button(
    input_frame, 
    text="Submit", 
    command=on_submit
)
submit_button.pack(pady=5)

result_label = tk.Label(root, text="")
result_label.pack(pady=10)

def restart():
    magic_game.create()

    # Clear any displayed image and remove reference to PhotoImage to force redraw
    image_label.config(image='')
    image_label.image = None

    print(magic_game.magic_number)

    result_label.config(text='')
    # clear the input and give it focus so the player can type immediately
    entry.delete(0, tk.END)
    entry.focus_set()

    entry.config(state="normal")
    submit_button.config(state="normal")
    # hide restart button until user wins again
    restart_button.pack_forget()

restart_button = tk.Button(input_frame,
    text="Restart",
    bg="green",
    command=restart
)
# don't pack the restart button now; show it only after a correct guess

root.mainloop()