import sys
import time
import threading

# ============================================================================
# PROGRESS BAR SHAPES
# ============================================================================
SHAPES = {
    "blocks": "█",
    "pipes": "|",
    "arrows": "►",
    "dots": "●",
    "squares": "■",
    "diamonds": "◆",
    "stars": "★",
    "hearts": "♥",
    "circles": "○",
    "triangles": "▲",
    "double_blocks": "█",
    "shade_blocks": "▓",
    "medium_shade": "▒",
    "light_shade": "░",
    "equals": "=",
    "hash": "#",
    "plus": "+",
    "x_marks": "×",
    "waves": "≈",
    "bullets": "•"
}

# ============================================================================
# COLOR THEMES
# ============================================================================
COLOR_THEMES = {
    # Purple & Pink Themes
    "purple_pink": {
        "colors": [(88, 0, 88), (180, 0, 180), (255, 192, 203), (255, 255, 255)],
        "description": "Classic purple to pink gradient"
    },
    "lavender_dream": {
        "colors": [(75, 0, 130), (138, 43, 226), (221, 160, 221), (230, 230, 250)],
        "description": "Indigo to lavender fade"
    },
    "magenta_burst": {
        "colors": [(139, 0, 139), (255, 0, 255), (255, 105, 180), (255, 240, 245)],
        "description": "Vibrant magenta explosion"
    },
    
    # Blue Themes
    "ocean_blue": {
        "colors": [(0, 20, 40), (0, 105, 148), (0, 191, 255), (173, 216, 230)],
        "description": "Deep ocean to sky blue"
    },
    "electric_blue": {
        "colors": [(0, 0, 139), (0, 0, 255), (30, 144, 255), (135, 206, 250)],
        "description": "Electric blue gradient"
    },
    "cyan_wave": {
        "colors": [(0, 100, 100), (0, 206, 209), (64, 224, 208), (175, 238, 238)],
        "description": "Teal to cyan waves"
    },
    "midnight": {
        "colors": [(25, 25, 112), (72, 61, 139), (123, 104, 238), (147, 112, 219)],
        "description": "Midnight blue mystery"
    },
    
    # Green Themes
    "forest_green": {
        "colors": [(0, 50, 0), (34, 139, 34), (144, 238, 144), (240, 255, 240)],
        "description": "Deep forest to light green"
    },
    "neon_green": {
        "colors": [(0, 100, 0), (0, 255, 0), (50, 205, 50), (152, 251, 152)],
        "description": "Neon green glow"
    },
    "mint_fresh": {
        "colors": [(0, 128, 128), (32, 178, 170), (72, 209, 204), (175, 238, 238)],
        "description": "Fresh mint gradient"
    },
    "lime_punch": {
        "colors": [(50, 100, 0), (124, 252, 0), (173, 255, 47), (240, 255, 0)],
        "description": "Lime to yellow punch"
    },
    
    # Red & Orange Themes
    "fire": {
        "colors": [(139, 0, 0), (255, 69, 0), (255, 165, 0), (255, 255, 0)],
        "description": "Burning fire effect"
    },
    "cherry_red": {
        "colors": [(139, 0, 0), (220, 20, 60), (255, 99, 71), (255, 160, 122)],
        "description": "Cherry red fade"
    },
    "sunset": {
        "colors": [(25, 25, 112), (138, 43, 226), (255, 140, 0), (255, 215, 0)],
        "description": "Beautiful sunset colors"
    },
    "volcano": {
        "colors": [(128, 0, 0), (178, 34, 34), (220, 20, 60), (255, 140, 0)],
        "description": "Volcanic eruption"
    },
    
    # Yellow & Gold Themes
    "golden_hour": {
        "colors": [(184, 134, 11), (218, 165, 32), (255, 215, 0), (255, 255, 224)],
        "description": "Golden hour magic"
    },
    "sunshine": {
        "colors": [(255, 140, 0), (255, 165, 0), (255, 215, 0), (255, 255, 0)],
        "description": "Bright sunshine"
    },
    
    # Multi-color Themes
    "rainbow": {
        "colors": [(148, 0, 211), (75, 0, 130), (0, 0, 255), (0, 255, 0), (255, 255, 0), (255, 127, 0), (255, 0, 0)],
        "description": "Full rainbow spectrum"
    },
    "cotton_candy": {
        "colors": [(255, 182, 193), (255, 192, 203), (176, 224, 230), (173, 216, 230)],
        "description": "Sweet cotton candy"
    },
    "tropical": {
        "colors": [(255, 20, 147), (255, 105, 180), (255, 215, 0), (50, 205, 50)],
        "description": "Tropical paradise"
    },
    "aurora": {
        "colors": [(0, 100, 0), (0, 255, 127), (64, 224, 208), (138, 43, 226)],
        "description": "Northern lights"
    },
    
    # Monochrome Themes
    "grayscale": {
        "colors": [(0, 0, 0), (85, 85, 85), (170, 170, 170), (255, 255, 255)],
        "description": "Classic black to white"
    },
    "silver": {
        "colors": [(105, 105, 105), (169, 169, 169), (192, 192, 192), (211, 211, 211)],
        "description": "Metallic silver"
    },
    
    # Dark Themes
    "dark_matter": {
        "colors": [(20, 20, 40), (40, 40, 80), (60, 60, 120), (100, 100, 160)],
        "description": "Deep space dark"
    },
    "cyberpunk": {
        "colors": [(138, 43, 226), (255, 0, 255), (0, 255, 255), (255, 255, 0)],
        "description": "Cyberpunk neon"
    },
    "matrix": {
        "colors": [(0, 50, 0), (0, 100, 0), (0, 200, 0), (0, 255, 0)],
        "description": "Matrix digital rain"
    },
    
    # Pastel Themes
    "pastel_dreams": {
        "colors": [(255, 218, 224), (255, 209, 220), (207, 186, 240), (189, 224, 254)],
        "description": "Soft pastel colors"
    },
    "baby_blue": {
        "colors": [(176, 224, 230), (173, 216, 230), (135, 206, 250), (240, 248, 255)],
        "description": "Gentle baby blue"
    },
    "peach": {
        "colors": [(255, 160, 122), (255, 182, 193), (255, 218, 185), (255, 239, 213)],
        "description": "Soft peach tones"
    }
}

# ============================================================================
# ANIMATION STYLES
# ============================================================================
ANIMATION_STYLES = {
    "smooth": {
        "delay": 0.03,
        "description": "Smooth continuous fill"
    },
    "fast": {
        "delay": 0.01,
        "description": "Quick progress"
    },
    "slow": {
        "delay": 0.05,
        "description": "Slow and steady"
    },
    "pulse": {
        "delay": 0.02,
        "description": "Pulsing effect"
    }
}

# ============================================================================
# HELPER FUNCTIONS
# ============================================================================

def interpolate_color(t, start, end):
    """Smoothly interpolate between two colors"""
    r = start[0] + (end[0] - start[0]) * t
    g = start[1] + (end[1] - start[1]) * t
    b = start[2] + (end[2] - start[2]) * t
    return (int(r), int(g), int(b))

def get_gradient_color(t, gradient):
    """Get color at position t (0-1) across the full gradient"""
    if t <= 0:
        return gradient[0]
    if t >= 1:
        return gradient[-1]
    
    num_segments = len(gradient) - 1
    scaled_t = t * num_segments
    segment = int(scaled_t)
    segment = min(segment, num_segments - 1)
    local_t = scaled_t - segment
    
    return interpolate_color(local_t, gradient[segment], gradient[segment + 1])

class ProgressBarRenderer:
    """Thread-safe progress bar renderer"""
    
    def __init__(self, shape="blocks", theme="purple_pink", speed="smooth", 
                 message="Processing", total_blocks=40):
        self.shape = SHAPES.get(shape, SHAPES["blocks"])
        self.gradient = COLOR_THEMES.get(theme, COLOR_THEMES["purple_pink"])["colors"]
        self.delay = ANIMATION_STYLES.get(speed, ANIMATION_STYLES["smooth"])["delay"]
        self.message = message
        self.total_blocks = total_blocks
        self.progress = 0
        self.running = False
        self.thread = None
        self.lock = threading.Lock()
        self.progress_details = None  # For storing detailed progress information
    
    def update_progress(self, percent, details=None):
        """Update progress percentage (0-100) and optional details"""
        with self.lock:
            self.progress = max(0, min(100, percent))
            if details:
                self.progress_details = details
    
    def _render_bar(self):
        """Render the progress bar"""
        with self.lock:
            progress = self.progress / 100.0
            filled_blocks = int(self.total_blocks * progress)
            bar = ""
            
            for i in range(self.total_blocks):
                if i < filled_blocks:
                    t = i / (self.total_blocks - 1) if self.total_blocks > 1 else 0
                    r, g, b = get_gradient_color(t, self.gradient)
                    bar += f"\033[38;2;{r};{g};{b}m{self.shape}\033[0m"
                else:
                    bar += " "
            
            percent = int(self.progress)
            
            # Include detailed progress information if available
            if self.progress_details and 'progress_text' in self.progress_details:
                # Clear to end of line ensures we overwrite any previous content
                return f"\r{self.message} [{bar}] {self.progress_details['progress_text']}\033[K"
            else:
                # Standard progress display
                return f"\r{self.message} [{bar}] {percent}%\033[K"
    
    def _animation_loop(self):
        """Animation loop running in separate thread"""
        while self.running:
            # Clear line and render updated bar
            sys.stdout.write(self._render_bar())
            sys.stdout.flush()
            time.sleep(self.delay)
    
    def start(self):
        """Start the progress bar animation"""
        self.running = True
        self.thread = threading.Thread(target=self._animation_loop, daemon=True)
        self.thread.start()
    
    def stop(self):
        """Stop the progress bar animation"""
        self.running = False
        if self.thread:
            self.thread.join(timeout=1)
        # Clear the line and return cursor to beginning
        sys.stdout.write("\r" + " " * 100 + "\r")
        sys.stdout.flush()
        
    def stop_with_final_render(self):
        """Stop the progress bar animation but leave the final state rendered"""
        self.running = False
        if self.thread:
            self.thread.join(timeout=1)
        # Render the final state but don't clear it
        sys.stdout.write(self._render_bar())
        sys.stdout.flush()
        # Add a newline to move to the next line
        sys.stdout.write("\n")
        sys.stdout.flush()
        
    def render_final_state(self):
        """Render the final state without stopping the animation thread"""
        # Render the final state but don't clear it
        with self.lock:
            sys.stdout.write(self._render_bar())
            sys.stdout.flush()
            # Add a newline to move to the next line
            sys.stdout.write("\n")
            sys.stdout.flush()
            
    def render_final_state_and_stop(self):
        """Render the final state and properly terminate the animation thread"""
        # Update progress to 100% for final state
        with self.lock:
            self.progress = 100
        
        # Stop the animation thread
        self.running = False
        if self.thread:
            self.thread.join(timeout=1)
        
        # Clear the line first (replace with spaces)
        sys.stdout.write('\r' + ' ' * 100)
        sys.stdout.flush()
        
        # Render one last time with 100% progress
        sys.stdout.write('\r' + self._render_bar())
        sys.stdout.flush()
        
        # Add a newline to ensure the progress bar stays visible
        # and the next output appears on a new line
        sys.stdout.write('\n')
        sys.stdout.flush()
            
    def freeze(self):
        """Freeze the progress bar (stop animation but keep current state)"""
        self.running = False
        if self.thread:
            self.thread.join(timeout=1)
        # We don't clear the line or add newlines, leaving it as is