import serial
import tkinter as tk
from tkinter import messagebox
from PIL import Image, ImageTk

# Set up the serial communication with Arduino
arduino = serial.Serial(port='COM4', baudrate=9600, timeout=1)  # Adjust to your port

# Temporary databases (clears upon program restart)
voters_db = {}
blacklist = set()
results = {
    "BJP": 0,
    "Congress": 0,
    "DMK": 0,
    "AIADMK": 0,
    "TVK": 0,
    "NOTA": 0,
}

# Image references to keep images loaded
image_references = []

# Function to display results

def show_results():
    # Calculate the winner based on the highest vote count
    max_votes = max(results.values())
    winners = [candidate for candidate, votes in results.items() if votes == max_votes]
    
    # Create a new top-level window for results display
    result_window = tk.Toplevel(root)
    result_window.title("Voting Results")
    result_window.geometry("400x550")
    result_window.configure(bg="#ffffff")

    # Header
    header_frame = tk.Frame(result_window, bg="#1a73e8")
    header_frame.pack(fill="x")
    tk.Label(header_frame, text="Voting Results", font=("Arial", 18, "bold"), bg="#1a73e8", fg="white").pack(pady=10)

    # Winner Section
    winner_frame = tk.Frame(result_window, bg="#ffd700", bd=2, relief="solid")
    winner_frame.pack(fill="x", padx=20, pady=15)
    
    # Display Winner(s)
    if winners:
        winner_text = "Winner" if len(winners) == 1 else "Winners"
        tk.Label(winner_frame, text=f"{winner_text}:", font=("Arial", 16, "bold"), bg="#ffd700", fg="#333").pack(pady=5)
        for winner in winners:
            tk.Label(winner_frame, text=winner, font=("Arial", 14), bg="#ffd700", fg="#000").pack()
    else:
        tk.Label(winner_frame, text="No votes cast yet", font=("Arial", 14), bg="#ffd700", fg="#000").pack()

    # Display results with colored frames for each candidate
    for candidate, votes in results.items():
        candidate_frame = tk.Frame(result_window, bg="#e8f0fe", bd=2, relief="solid")
        candidate_frame.pack(fill="x", padx=20, pady=5)
        
        # Candidate Name
        tk.Label(candidate_frame, text=candidate, font=("Arial", 14, "bold"), bg="#e8f0fe", fg="#333").grid(row=0, column=0, padx=10, pady=10, sticky="w")
        
        # Votes Display
        tk.Label(candidate_frame, text=f"Votes: {votes}", font=("Arial", 12), bg="#e8f0fe", fg="#555").grid(row=0, column=1, padx=10, pady=10, sticky="e")

    # Blacklisted voters section
    blacklist_frame = tk.Frame(result_window, bg="#ffcccc", bd=2, relief="solid")
    blacklist_frame.pack(fill="x", padx=20, pady=15)
    tk.Label(blacklist_frame, text="Blacklisted Voters", font=("Arial", 14, "bold"), bg="#ffcccc", fg="#800000").pack(pady=5)

    # Display blacklisted voters
    if blacklist:
        for voter in blacklist:
            tk.Label(blacklist_frame, text=f"Voter ID: {voter}", font=("Arial", 12), bg="#ffcccc", fg="#660000").pack(pady=2)
    else:
        tk.Label(blacklist_frame, text="None", font=("Arial", 12), bg="#ffcccc", fg="#660000").pack(pady=2)

    # Close button at the bottom
    tk.Button(result_window, text="Close", command=result_window.destroy, bg="#d93025", fg="white", font=("Arial", 12, "bold"),
              width=10).pack(pady=20)


# Function to process a vote
# Function to process a vote
def process_vote(voter_id):
    if voter_id in blacklist:
        messagebox.showwarning("Blacklisted", f"Voter {voter_id} is blacklisted!")
    elif voters_db.get(voter_id) == False:
        def cast_vote(candidate):
            results[candidate['party']] += 1
            voters_db[voter_id] = True
            messagebox.showinfo("Vote Cast", f"Vote cast for {candidate['party']}!")
            vote_window.destroy()
            voting_prompt()

        vote_window = tk.Toplevel(root)
        vote_window.title(f"Voter {voter_id} Voting")
        vote_window.geometry("500x600")
        vote_window.configure(bg="#e8f0fe")

        tk.Label(vote_window, text="Choose a Candidate", font=("Arial", 16, "bold"), bg="#ffcc00", fg="#000").pack(pady=10)

        # Create a frame for the scrollable area
        scrollable_frame = tk.Frame(vote_window)
        scrollable_frame.pack(fill=tk.BOTH, expand=True)

        # Create a canvas to enable scrolling
        canvas = tk.Canvas(scrollable_frame, bg="#e8f0fe")
        canvas.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

        # Create a vertical scrollbar
        scrollbar = tk.Scrollbar(scrollable_frame, orient="vertical", command=canvas.yview)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

        # Configure the canvas to work with the scrollbar
        canvas.configure(yscrollcommand=scrollbar.set)

        # Create another frame inside the canvas for candidates
        candidates_frame = tk.Frame(canvas, bg="#e8f0fe")
        canvas.create_window((0, 0), window=candidates_frame, anchor="nw")

        # Add candidates data
        candidates = [
            {'party': "BJP", 'owner_img': "images/modi.jpg", 'symbol_img': "images/bjp.jpg"},
            {'party': "Congress", 'owner_img': "images/owner_congress.jpg", 'symbol_img': "images/symbol_congress.jpg"},
            {'party': "DMK", 'owner_img': "images/owner_dmk.jpg", 'symbol_img': "images/dmk.jpg"},
            {'party': "AIADMK", 'owner_img': "images/owner_admk.jpg", 'symbol_img': "images/symbol_admk.jpg"},
            {'party': "TVK", 'owner_img': "images/owner_tvk.jpg", 'symbol_img': "images/symbol_tvk.jpg"},
            {'party': "NOTA", 'owner_img': "images/owner_nota.jpg", 'symbol_img': "images/symbol_nota.jpg"},
        ]

        # Add candidate frames
        for candidate in candidates:
            candidate_frame = tk.Frame(candidates_frame, bg="#e8f0fe", bd=2, relief="groove")
            candidate_frame.pack(pady=10, padx=10, fill="x")

            # Load and display Owner Image
            owner_image = Image.open(candidate['owner_img'])
            owner_image = owner_image.resize((100, 100), Image.LANCZOS)
            owner_photo = ImageTk.PhotoImage(owner_image)
            image_references.append(owner_photo)
            tk.Label(candidate_frame, image=owner_photo, bg="#e8f0fe").pack(side="left", padx=10)

            # Candidate Party Name
            tk.Label(candidate_frame, text=candidate['party'], font=("Arial", 14), bg="#e8f0fe", fg="#000").pack(side="top")

            # Load and display Party Symbol Image
            symbol_image = Image.open(candidate['symbol_img'])
            symbol_image = symbol_image.resize((100, 100), Image.LANCZOS)
            symbol_photo = ImageTk.PhotoImage(symbol_image)
            image_references.append(symbol_photo)
            tk.Label(candidate_frame, image=symbol_photo, bg="#e8f0fe").pack(side="left", padx=10)

            # Button to vote for this candidate
            tk.Button(candidate_frame, text="Vote", command=lambda c=candidate: cast_vote(c), bg="#1a73e8", fg="white", font=("Arial", 12)).pack(side="right", padx=10)

        # Update the scrollregion to encompass the frame
        candidates_frame.update_idletasks()  # Update the frame's size
        canvas.config(scrollregion=canvas.bbox("all"))  # Configure the scroll region

    else:
        messagebox.showwarning("Already Voted", f"Voter {voter_id} has already voted. Adding to blacklist.")
        blacklist.add(voter_id)
        voting_prompt()


# Function to continuously scan fingerprint until detected
def continuous_scanning():
    status_label.config(text="Waiting for fingerprint scan...")
    while True:
        voter_id = read_fingerprint()
        if voter_id:
            if voter_id not in voters_db:
                voters_db[voter_id] = False
            process_vote(voter_id)
            break
        root.update()

# Function to read data from Arduino
def read_from_arduino():
    try:
        data = arduino.readline().decode('utf-8').strip()
        return int(data) if data.isdigit() else None
    except:
        return None

# Function to read fingerprint
def read_fingerprint():
    return read_from_arduino()

# Function to validate user details and start scanning
def validate_and_scan(name, age, gender, voter_id):
    if not name or not age.isdigit() or int(age) < 18 or gender == "Select" or not voter_id.isdigit():
        messagebox.showwarning("Input Error", "Please enter valid details.")
    else:
        continuous_scanning()

# Voting prompt UI
def voting_prompt():
    user_details_window = tk.Toplevel(root)
    user_details_window.title("Enter Your Details")
    user_details_window.geometry("400x400")
    user_details_window.configure(bg="#e8f0fe")

    tk.Label(user_details_window, text="Enter Your Details", font=("Arial", 16, "bold"), bg="#1a73e8", fg="white").pack(fill="x", pady=10)

    fields = {"Name:": None, "Age (18+):": None, "Gender:": None, "Voter ID:": None}
    for label_text in fields:
        frame = tk.Frame(user_details_window, bg="#e8f0fe")
        frame.pack(fill="x", padx=20, pady=5)
        tk.Label(frame, text=label_text, font=("Arial", 12), bg="#e8f0fe", fg="#333").pack(side="left")

        if label_text == "Gender:":
            # Dropdown for gender selection
            gender_var = tk.StringVar(value="Select")  # Default value
            gender_options = ["Select", "Male", "Female", "Other"]
            option_menu = tk.OptionMenu(frame, gender_var, *gender_options)
            option_menu.config(font=("Arial", 12), bg="#ffffff", fg="#333")
            option_menu.pack(side="right", fill="x", expand=True)
            fields[label_text] = gender_var  # Store the variable instead of an entry
        else:
            entry = tk.Entry(frame, font=("Arial", 12))
            entry.pack(side="right", fill="x", expand=True)
            fields[label_text] = entry

    tk.Button(user_details_window, text="Scan Fingerprint", font=("Arial", 12, "bold"),
              bg="#34a853", fg="white", activebackground="#0f9d58", activeforeground="white",
              command=lambda: validate_and_scan(fields["Name:"].get(), fields["Age (18+):"].get(), fields["Gender:"].get(), fields["Voter ID:"].get())).pack(pady=20)
def toggle_fullscreen(event=None):
    root.attributes("-fullscreen", not root.attributes("-fullscreen"))


# Main UI setup
root = tk.Tk()
root.title("Fingerprint Voting System")
root.geometry("500x450")
root.configure(bg="#e8f0fe")

# Set the window to full screen
root.attributes("-fullscreen", True)
root.bind("<Escape>", toggle_fullscreen)
# Header
header = tk.Label(root, text="Fingerprint Voting System", font=("Arial", 20, "bold"), bg="#1a73e8", fg="white")
header.pack(fill="x", pady=10)

status_label = tk.Label(root, text="Welcome! Start the voting process by pressing Start.", font=("Arial", 12), bg="#e8f0fe", fg="#333")
status_label.pack(pady=20)

button_style = {
    "font": ("Arial", 12, "bold"), "bg": "#1a73e8", "fg": "white",
    "activebackground": "#174ea6", "activeforeground": "white",
    "width": 20, "height": 2
}

# Voting buttons and functionality
tk.Button(root, text="Start Voting", command=voting_prompt, **button_style).pack(pady=10)
tk.Button(root, text="Show Results", command=show_results, **button_style).pack(pady=10)
tk.Button(root, text="View Blacklisted Voters", command=lambda: messagebox.showinfo("Blacklisted Voters", ", ".join(map(str, blacklist)) if blacklist else "No blacklisted voters."), **button_style).pack(pady=10)
tk.Button(root, text="Exit", command=root.quit, bg="#d93025", fg="white", activebackground="#a50e0e", activeforeground="white", font=("Arial", 12, "bold"), width=20, height=2).pack(pady=20)

root.mainloop()
