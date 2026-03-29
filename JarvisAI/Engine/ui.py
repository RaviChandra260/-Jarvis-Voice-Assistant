import tkinter as tk
import math
import random
import colorsys

# This global variable acts as the bridge between your AI and your UI
CURRENT_STATE = "IDLE" 

def set_state(new_state):
    global CURRENT_STATE
    CURRENT_STATE = new_state

class JarvisUI:
    def __init__(self):
        self.root = tk.Tk()
        self.root.overrideredirect(True)
        self.root.attributes('-topmost', True)
        self.root.config(bg='black')
        self.root.attributes('-transparentcolor', 'black')
        
        w, h = 400, 400
        x = (self.root.winfo_screenwidth() // 2) - (w // 2)
        y = self.root.winfo_screenheight() - h - 80 
        self.root.geometry(f"{w}x{h}+{x}+{y}")
        
        self.canvas = tk.Canvas(self.root, width=w, height=h, bg='black', highlightthickness=0)
        self.canvas.pack()
        
        self.points_data = [] 
        for _ in range(700):
            theta = random.uniform(0, 2 * math.pi)
            phi = math.acos(random.uniform(-1, 1))
            self.points_data.append((
                math.sin(phi) * math.cos(theta),
                math.sin(phi) * math.sin(theta),
                math.cos(phi),
                theta / (2 * math.pi)
            ))
            
        self.angle_y = 0
        self.angle_x = 0
        self.animate()

    def get_color(self, z, hue, state):
        brightness = 0.2 + 0.8 * ((z + 1) / 2)
        if state == "LISTENING":
            return '#00e5ff' if z > 0 else '#00606b'
        elif state == "PROCESSING":
            return '#ffab00' if z > 0 else '#6b4800'
        elif state == "SPEAKING":
            rgb = colorsys.hsv_to_rgb(hue, 0.9, brightness)
            return '#{:02x}{:02x}{:02x}'.format(int(rgb[0]*255), int(rgb[1]*255), int(rgb[2]*255))
        else: # IDLE
            intensity = int(100 * brightness)
            return f'#{intensity:02x}{intensity:02x}{intensity:02x}'

    def animate(self):
        try:
            self.canvas.delete("all")
            global CURRENT_STATE
            
            # Spin speed based on state
            if CURRENT_STATE == "PROCESSING":
                self.angle_y += 0.12 
                self.angle_x += 0.06
            else:
                self.angle_y += 0.05 
                self.angle_x += 0.02
                
            sin_y, cos_y = math.sin(self.angle_y), math.cos(self.angle_y)
            sin_x, cos_x = math.sin(self.angle_x), math.cos(self.angle_x)
            
            radius = 65 
            if CURRENT_STATE == "SPEAKING":
                radius += 8 * math.sin(self.angle_y * 5) # Breathing effect
                
            rendered_points = []
            for px, py, pz, hue in self.points_data:
                rot_x1 = px * cos_y - pz * sin_y
                rot_z1 = pz * cos_y + px * sin_y
                rot_y2 = py * cos_x - rot_z1 * sin_x
                rot_z2 = rot_z1 * cos_x + py * sin_x
                
                depth = 300 / (300 + (rot_z2 * radius))
                rendered_points.append((200 + (rot_x1 * radius * depth), 220 + (rot_y2 * radius * depth), rot_z2, hue))
                
            rendered_points.sort(key=lambda item: item[2])
            
            for sx, sy, z, hue in rendered_points:
                dot = 1.5 if z > -0.2 else 1.0
                self.canvas.create_oval(sx - dot, sy - dot, sx + dot, sy + dot, fill=self.get_color(z, hue, CURRENT_STATE), outline="")

            # Dynamic Text
            text_map = {"IDLE": ("Idle", "#555555"), "LISTENING": ("Listening...", "#00e5ff"), 
                        "PROCESSING": ("Thinking...", "#ffab00"), "SPEAKING": ("Jarvis Speaking", "#00ff88")}
            display, col = text_map.get(CURRENT_STATE, ("Idle", "#555555"))
            self.canvas.create_text(200, 320, text=display, fill=col, font=("Segoe UI", 13, "bold"))
            
            self.root.after(30, self.animate)
        except Exception:
            pass

def run_ui():
    app = JarvisUI()
    app.root.mainloop()