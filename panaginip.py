import tkinter as tk

lyrics_lines = [
    "Parang panaginip",
    "'Pag ika'y aking kapiling",
    "Huwag kang tumingin sa 'kin",
    "Ako ay nahuhumaling",
    "Ako ay nahuhumaling",
    "Sa 'yoooooooooooooooo"
]

current_index = [0]
main_window = [None]

def create_lyric_window(lyric_text, title="Panaginip", x_pos=None, y_pos=None):
    if main_window[0] is not None:
        try:
            main_window[0].destroy()
        except:
            pass
    
    window = tk.Tk()
    main_window[0] = window
    window.overrideredirect(True)
    window.geometry("350x150")
    window.resizable(False, False)
    window.configure(bg="#d4d0c8")
    
    # Set position if provided, otherwise center on screen
    if x_pos is not None and y_pos is not None:
        window.geometry(f"350x150+{x_pos}+{y_pos}")
    
    # Start with transparent for fade-in effect
    window.attributes('-alpha', 0.0)
    
    # Custom title bar
    title_bar = tk.Frame(window, bg="#d4d0c8", relief=tk.FLAT, bd=0)
    title_bar.pack(fill=tk.X)
    
    # Title label
    title_label = tk.Label(title_bar, text=title, 
                           bg="#d4d0c8", fg="#000", 
                           font=("Segoe UI", 9), anchor="w")
    title_label.pack(side=tk.LEFT, padx=10, pady=5)
    
    # Close button
    close_button = tk.Button(title_bar, text="✕", 
                            command=window.destroy,
                            bg="#d4d0c8", fg="#000",
                            font=("Segoe UI", 10),
                            relief=tk.FLAT,
                            bd=0,
                            padx=8, pady=2,
                            cursor="hand2")
    close_button.pack(side=tk.RIGHT, padx=5, pady=2)
    
    # Main content area
    content_frame = tk.Frame(window, bg="#d4d0c8")
    content_frame.pack(fill=tk.BOTH, expand=True, padx=15, pady=15)
    
    # Info icon
    icon_canvas = tk.Canvas(content_frame, width=50, height=50, 
                            bg="#d4d0c8", highlightthickness=0)
    icon_canvas.pack(side=tk.LEFT, padx=(20, 0))
    icon_canvas.create_oval(5, 5, 45, 45, fill="#a0c0e0", outline="#3d5a7e", width=2)
    icon_canvas.create_text(25, 25, text="i", font=("Arial", 26, "bold"), fill="#1a3a52")
    
    # Message text
    message_label = tk.Label(content_frame, text=lyric_text, 
                            bg="#d4d0c8", font=("Segoe UI", 11), 
                            justify=tk.LEFT, fg="#000",
                            anchor="w")
    message_label.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(30, 0))
    
    # Button frame
    button_frame = tk.Frame(window, bg="#d4d0c8")
    button_frame.pack(pady=(0, 15))
    
    # Fade in function - ultra smooth and fast (50 steps x 1ms = 50ms total)
    def fade_in(alpha=0.0):
        if alpha < 1.0:
            alpha += 0.02  # 50 steps for ultra-smooth animation
            window.attributes('-alpha', min(alpha, 1.0))
            window.after(1, lambda: fade_in(alpha))  # 1ms interval
    
    # Fade out function - ultra smooth and fast (50 steps x 1ms = 50ms total)
    def fade_out(alpha=1.0):
        if alpha > 0.0:
            alpha -= 0.02  # 50 steps for ultra-smooth animation
            window.attributes('-alpha', max(alpha, 0.0))
            window.after(1, lambda: fade_out(alpha))  # 1ms interval
        else:
            # Get current position before destroying
            current_x = window.winfo_x()
            current_y = window.winfo_y()
            
            # Move to next lyric
            current_index[0] += 1
            
            # Destroy current window
            window.destroy()
            
            # Open next lyric if available
            if current_index[0] < len(lyrics_lines):
                create_lyric_window(lyrics_lines[current_index[0]], title, current_x, current_y)
    
    def on_ok():
        # Disable button to prevent multiple clicks
        ok_button.config(state=tk.DISABLED)
        # Start fade out
        fade_out()
    
    # OK button
    ok_button = tk.Button(button_frame, text="OK", width=12, height=1,
                          command=on_ok, 
                          bg="#d4d0c8", 
                          relief=tk.RAISED, 
                          bd=2, 
                          font=("Segoe UI", 9),
                          cursor="hand2",
                          activebackground="#e8e4dc")
    ok_button.pack()
    
    # Make window draggable
    def start_move(event):
        window.x = event.x
        window.y = event.y
    
    def do_move(event):
        x = window.winfo_x() + (event.x - window.x)
        y = window.winfo_y() + (event.y - window.y)
        window.geometry(f"+{x}+{y}")
    
    title_bar.bind("<Button-1>", start_move)
    title_bar.bind("<B1-Motion>", do_move)
    title_label.bind("<Button-1>", start_move)
    title_label.bind("<B1-Motion>", do_move)
    
    # Start fade in animation
    window.after(5, fade_in)
    
    return window

# Start with first lyric
root = create_lyric_window(lyrics_lines[0], "Panaginip")
root.mainloop()