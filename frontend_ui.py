import tkinter as tk
from tkinter import ttk
import cv2
import pygame
import time

# ================== INIT ==================
pygame.mixer.init()

camera_on = False
detection_active = False
music_paused = False
song_start_time = 0

# ================== ROOT ==================
root = tk.Tk()
root.title("Emotion Based Music Player")
root.geometry("1200x700")
root.configure(bg="#0f172a")

# ================== STYLE =================
style = ttk.Style()
style.theme_use("clam")
style.configure("TButton", font=("Segoe UI", 11, "bold"), padding=10)

# ================== HEADER =================
header = tk.Frame(root, bg="#020617", height=60)
header.pack(fill="x")

tk.Label(
    header,
    text="🎵 Emotion Based Music Recommendation System",
    bg="#020617",
    fg="#22c55e",
    font=("Segoe UI", 18, "bold")
).pack(pady=10)

# ================== CONTROL BAR =================
control_bar = tk.Frame(root, bg="#020617")
control_bar.pack(fill="x", pady=10)

# ================== CAMERA PLACEHOLDER =================
camera_frame = tk.Frame(root, bg="#020617", width=600, height=400)
camera_frame.pack(side="left", padx=20, pady=10)

camera_label = tk.Label(
    camera_frame,
    text="📷 Camera is OFF",
    bg="#020617",
    fg="#64748b",
    font=("Segoe UI", 14),
    width=50,
    height=20
)
camera_label.pack()

# ================== PLAYLIST =================
playlist_frame = tk.Frame(root, bg="#020617", width=400)
playlist_frame.pack(side="right", fill="y", padx=20)

tk.Label(
    playlist_frame,
    text="🎶 Playlist",
    bg="#020617",
    fg="white",
    font=("Segoe UI", 14, "bold")
).pack(pady=10)

playlist = tk.Listbox(
    playlist_frame,
    bg="#020617",
    fg="white",
    selectbackground="#22c55e",
    font=("Segoe UI", 11),
    borderwidth=0,
    highlightthickness=0
)
playlist.pack(fill="both", expand=True, padx=10, pady=10)

for s in ["song1.mp3", "song2.mp3", "song3.mp3"]:
    playlist.insert(tk.END, s)

# ================== NOW PLAYING =================
now_playing = tk.Label(
    root,
    text="▶️ Now Playing: None",
    bg="#0f172a",
    fg="#22c55e",
    font=("Segoe UI", 14, "bold")
)
now_playing.pack(pady=10)

# ================== LOGIC FUNCTIONS =================
def open_camera():
    global camera_on
    camera_on = not camera_on
    if camera_on:
        camera_label.config(text="📷 Camera ON")
    else:
        camera_label.config(text="📷 Camera OFF")

def detect_emotion():
    global detection_active
    detection_active = True
    now_playing.config(text="🙂 Detecting Emotion...")

def change_emotion():
    global detection_active
    detection_active = False
    now_playing.config(text="🔁 Change Emotion (Ready)")

def play_pause():
    global music_paused
    if pygame.mixer.music.get_busy():
        if music_paused:
            pygame.mixer.music.unpause()
            music_paused = False
            now_playing.config(text="▶️ Music Playing")
        else:
            pygame.mixer.music.pause()
            music_paused = True
            now_playing.config(text="⏸️ Music Paused")

def seek_forward():
    global song_start_time
    pos = int(time.time() - song_start_time)
    pygame.mixer.music.play(start=pos + 10)
    song_start_time = time.time() - (pos + 10)

def seek_backward():
    global song_start_time
    pos = int(time.time() - song_start_time)
    new_pos = max(0, pos - 10)
    pygame.mixer.music.play(start=new_pos)
    song_start_time = time.time() - new_pos

def exit_app():
    pygame.mixer.music.stop()
    pygame.mixer.quit()
    root.destroy()

# ================== BUTTONS =================
ttk.Button(control_bar, text="🎥 Open Camera", command=open_camera).pack(side="left", padx=10)
ttk.Button(control_bar, text="🙂 Detect Emotion", command=detect_emotion).pack(side="left", padx=10)
ttk.Button(control_bar, text="🔁 Change Emotion", command=change_emotion).pack(side="left", padx=10)

controls = tk.Frame(root, bg="#0f172a")
controls.pack(pady=10)

ttk.Button(controls, text="⏪ -10s", command=seek_backward).grid(row=0, column=0, padx=10)
ttk.Button(controls, text="⏯ Play / Pause", command=play_pause).grid(row=0, column=1, padx=10)
ttk.Button(controls, text="⏩ +10s", command=seek_forward).grid(row=0, column=2, padx=10)

ttk.Button(root, text="❌ Exit", command=exit_app).pack(pady=15)

root.mainloop()
def update_now_playing(song_name, is_playing):
    if is_playing and song_name:
        now_playing.config(text=f"▶️ Now Playing: {song_name}")
    else:
        now_playing.config(text="▶️ Now Playing: None")

def play_song(index, position):
    global current_song_index, current_song_path, song_start_time
    if 0 <= index < len(playlist_songs):
        current_song_index = index
        current_song_path = playlist_songs[index]
        pygame.mixer.music.load(current_song_path)
        pygame.mixer.music.play(start=position)
        song_start_time = time.time() - position
        update_now_playing(os.path.basename(current_song_path), True)

update_now_playing(os.path.basename(current_song_path), True)

def play_selected_song(event=None):
    sel = playlist_box.curselection()
    if sel:
        play_song(sel[0], 0)
def seek_forward():
    if current_song_path:
        pos = int(time.time() - song_start_time)
        play_song(current_song_index, pos + SEEK_STEP)
def seek_backward():
    if current_song_path:
        pos = int(time.time() - song_start_time)
        play_song(current_song_index, max(0, pos - SEEK_STEP))
def load_playlist_and_play(emotion):
    global playlist_songs
    folder = emotion_map.get(emotion)
    if not folder:
        return

    playlist_songs = [
        os.path.join(folder, f)
        for f in os.listdir(folder)
        if f.endswith(".mp3")
    ]

    playlist_box.delete(0, tk.END)
    for s in playlist_songs:
        playlist_box.insert(tk.END, os.path.basename(s))

    play_song(0, 0)
playlist_box = tk.Listbox(
    playlist_frame,
    bg="#0f172a",
    fg="white",
    selectbackground="#22c55e",
    font=("Segoe UI", 11),
    borderwidth=0,
    highlightthickness=0
)
playlist_box.pack(fill="both", expand=True, padx=10, pady=10)

for s in ["song1.mp3", "song2.mp3", "song3.mp3"]:
    playlist_box.insert(tk.END, s)
    

