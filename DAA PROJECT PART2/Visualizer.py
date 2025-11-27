import random
import math
import time
import tkinter as tk
from tkinter import filedialog, messagebox, scrolledtext, ttk
import os
import threading

try:
    import matplotlib
    matplotlib.use('TkAgg')
    from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
    import matplotlib.pyplot as plt
    HAS_MATPLOTLIB = True
except Exception:
    HAS_MATPLOTLIB = False


def ensure_dir(path):
    """Create directory if it doesn't exist"""
    os.makedirs(path, exist_ok=True)

INPUT_DIR = "generated_inputs"
ensure_dir(INPUT_DIR)

def generate_points_file(filepath, n=150, seed=None):
    """Generate a file with n random 2D points"""
    if seed is not None:
        random.seed(seed)
    with open(filepath, 'w') as f:
        f.write(str(n) + "\n")
        for _ in range(n):
            x = round(random.uniform(0, 1000), 3)
            y = round(random.uniform(0, 1000), 3)
            f.write(f"{x} {y}\n")

def random_big_int_str(digits):
    """Generate a random integer string with specified number of digits"""
    s = [str(random.randint(1, 9))]  # First digit non-zero
    s += [str(random.randint(0, 9)) for _ in range(digits - 1)]
    return ''.join(s)

def generate_integer_file(filepath, digits=120, seed=None):
    """Generate a file with two large integers"""
    if seed is not None:
        random.seed(seed)
    with open(filepath, 'w') as f:
        a = random_big_int_str(digits)
        b = random_big_int_str(digits)
        f.write(a + "\n")
        f.write(b + "\n")

def generate_all_inputs():
    """Generate 10 files for each algorithm with varying complexities"""
    points_dir = os.path.join(INPUT_DIR, 'points')
    ints_dir = os.path.join(INPUT_DIR, 'integers')
    ensure_dir(points_dir)
    ensure_dir(ints_dir)

    # Simplified and clear digit sizes for integer files
    digit_sizes = [120, 125, 130, 150, 500, 140, 250, 180, 350, 220]
    
    for i in range(1, 11):
        # Points: varying from 120 to 300 points
        n = 100 + i * 20  # Progressive: 120, 140, 160, ..., 300
        pfile = os.path.join(points_dir, f'points_{i}.txt')
        generate_points_file(pfile, n=n, seed=i*10)
        
        # Integers: varying digit counts
        digits = digit_sizes[i-1]
        intfile = os.path.join(ints_dir, f'ints_{i}.txt')
        generate_integer_file(intfile, digits=digits, seed=i*10)

    return len(digit_sizes) * 2  # Total files generated


# Closest Pair Algorithm


def euclidean_distance(p1, p2):
    """Calculate Euclidean distance between two points"""
    return math.hypot(p1[0] - p2[0], p1[1] - p2[1])

def brute_force_closest(points):
    """Brute force O(n²) closest pair for base case"""
    min_d = float('inf')
    pair = (None, None)
    n = len(points)
    for i in range(n):
        for j in range(i+1, n):
            d = euclidean_distance(points[i], points[j])
            if d < min_d:
                min_d = d
                pair = (points[i], points[j])
    return min_d, pair

def strip_closest(strip, d):
    """Find closest pair in strip with distance < d"""
    min_d = d
    pair = (None, None)
    n = len(strip)
    
    for i in range(n):
        j = i + 1
        
        while j < n and (strip[j][1] - strip[i][1]) < min_d:
            dist = euclidean_distance(strip[i], strip[j])
            if dist < min_d:
                min_d = dist
                pair = (strip[i], strip[j])
            j += 1
    return min_d, pair

def closest_pair_rec(px, py):
    """Recursive divide & conquer closest pair
    Time Complexity: O(n log n)
    """
    n = len(px)
    
    # Base case: use brute force for small inputs
    if n <= 3:
        return brute_force_closest(px)

    # Divide: split at median
    mid = n // 2
    Qx = px[:mid]
    Rx = px[mid:]
    midpoint_x = px[mid][0]

    # Separate py into left and right
    Qy = [p for p in py if p[0] <= midpoint_x]
    Ry = [p for p in py if p[0] > midpoint_x]

    # Conquer: recursively find closest in each half
    dl, pair_l = closest_pair_rec(Qx, Qy)
    dr, pair_r = closest_pair_rec(Rx, Ry)

    # Determine minimum from both halves
    if dl < dr:
        d = dl
        min_pair = pair_l
    else:
        d = dr
        min_pair = pair_r

    # Combine: check strip for closer pairs
    strip = [p for p in py if abs(p[0] - midpoint_x) < d]
    ds, pair_s = strip_closest(strip, d)

    if ds < d:
        return ds, pair_s
    return d, min_pair

def closest_pair(points):
    """Main function for closest pair algorithm"""
    if len(points) < 2:
        return None
    # Sort by x and y coordinates
    px = sorted(points, key=lambda p: (p[0], p[1]))
    py = sorted(points, key=lambda p: (p[1], p[0]))
    return closest_pair_rec(px, py)


# Karatsuba Algorithm


def karatsuba_multiply(x_str, y_str, depth=0):
    """Karatsuba multiplication algorithm
    Time Complexity: O(n^log₂3) ≈ O(n^1.585)
    """
    # Remove leading zeros
    x_str = x_str.lstrip('0') or '0'
    y_str = y_str.lstrip('0') or '0'

    # Base cases
    if x_str == '0' or y_str == '0':
        return '0'
    if len(x_str) < 10 or len(y_str) < 10:
        return str(int(x_str) * int(y_str))

    # Equalize lengths by padding
    n = max(len(x_str), len(y_str))
    if n % 2 != 0:
        n += 1
    x_str = x_str.zfill(n)
    y_str = y_str.zfill(n)

    m = n // 2
    
    
    a = x_str[:m]
    b = x_str[m:]
    c = y_str[:m]
    d = y_str[m:]

    # Three recursive multiplications
    ac = karatsuba_multiply(a, c, depth+1)
    bd = karatsuba_multiply(b, d, depth+1)
    
    
    a_plus_b = str(int(a) + int(b))
    c_plus_d = str(int(c) + int(d))
    adbc = karatsuba_multiply(a_plus_b, c_plus_d, depth+1)

    
    ac_int = int(ac)
    bd_int = int(bd)
    adbc_int = int(adbc)
    middle = adbc_int - ac_int - bd_int

    
    product = ac_int * (10 ** (2 * (n - m))) + middle * (10 ** (n - m)) + bd_int
    return str(product)



def read_points_file(filepath):
    """Read points from file format: n\nx1 y1\nx2 y2\n..."""
    with open(filepath, 'r') as f:
        lines = [line.strip() for line in f if line.strip()]
    
    if not lines:
        raise ValueError('Empty file')
    
    try:
        n = int(lines[0])
        coords = []
        for line in lines[1:1+n]:
            parts = line.split()
            if len(parts) < 2:
                raise ValueError('Invalid point line: ' + line)
            x = float(parts[0])
            y = float(parts[1])
            coords.append((x, y))
        return coords
    except Exception as e:
        # Fallback: parse each line as coordinates
        coords = []
        for line in lines:
            parts = line.split()
            if len(parts) >= 2:
                try:
                    coords.append((float(parts[0]), float(parts[1])))
                except:
                    pass
        if len(coords) < 2:
            raise ValueError('Failed to parse points file')
        return coords

def read_integers_file(filepath):
    """Read two large integers from file"""
    with open(filepath, 'r') as f:
        lines = [line.strip() for line in f if line.strip()]
    
    if len(lines) < 2:
        raise ValueError('Integer file must contain at least two non-empty lines')
    
    a = lines[0]
    b = lines[1]
    
    if not (a.isdigit() and b.isdigit()):
        raise ValueError('Integer file lines must contain digits only')
    
    return a.lstrip('0') or '0', b.lstrip('0') or '0'

def detect_file_type(filepath):
    """Auto-detect whether file contains points or integers"""
    with open(filepath, 'r') as f:
        lines = [line.strip() for line in f if line.strip()]
    
    if not lines:
        raise ValueError('Empty file')
    
    # If first two lines are long digit strings -> integers
    if len(lines) >= 2 and lines[0].isdigit() and lines[1].isdigit():
        if len(lines[0]) > 50 or len(lines[1]) > 50:  # Large numbers
            return 'integers'
    
    try:
        n = int(lines[0])
        if n < 1000 and len(lines) >= 1 + n:
            # Check if lines are coordinate pairs
            for line in lines[1:min(1+n, len(lines))]:
                parts = line.split()
                if len(parts) >= 2:
                    float(parts[0])
                    float(parts[1])
            return 'points'
    except:
        pass
    
    return 'points'  



class App:
    def __init__(self, master):
        self.master = master
        master.title('Divide & Conquer Algorithms – Closest Pair & Karatsuba')
        master.geometry('1100x800')
        master.configure(bg='#f0f0f0')
        
        # Styling
        style = ttk.Style()
        style.theme_use('clam')
        
        self.setup_ui()
        
        # Data storage
        self.loaded_type = None
        self.loaded_points = None
        self.loaded_ints = None
        self.is_running = False

    def setup_ui(self):
        """Create all UI components"""
        
        top_frame = tk.Frame(self.master, bg='#f0f0f0')
        top_frame.pack(fill=tk.X, padx=10, pady=8)
        
        tk.Label(top_frame, text='Input File:', bg='#f0f0f0', font=('Arial', 10, 'bold')).pack(side=tk.LEFT)
        self.file_entry = tk.Entry(top_frame, width=60, font=('Arial', 9))
        self.file_entry.pack(side=tk.LEFT, padx=8)
        
        tk.Button(top_frame, text='📁 Browse', command=self.browse_file, 
                 bg='#4CAF50', fg='white', padx=10).pack(side=tk.LEFT)
        tk.Button(top_frame, text='⚙️ Generate Inputs', command=self.generate_inputs,
                 bg='#2196F3', fg='white', padx=10).pack(side=tk.LEFT, padx=5)
        
        
        middle = tk.Frame(self.master, bg='#f0f0f0')
        middle.pack(fill=tk.BOTH, expand=True, padx=10, pady=5)
        
        
        left = tk.Frame(middle, bg='#f0f0f0')
        left.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        
        tk.Label(left, text='📄 File Contents:', bg='#f0f0f0', 
                font=('Arial', 10, 'bold')).pack(anchor='w')
        self.content_box = scrolledtext.ScrolledText(left, width=50, height=25,
                                                     font=('Courier', 9), wrap=tk.WORD)
        self.content_box.pack(fill=tk.BOTH, expand=True, pady=5)
        
       
        btn_frame = tk.Frame(left, bg='#f0f0f0')
        btn_frame.pack(fill=tk.X, pady=5)
        
        tk.Button(btn_frame, text='🔍 Detect & Load', command=self.detect_and_load,
                 bg='#FF9800', fg='white', padx=8).pack(side=tk.LEFT, padx=2)
        tk.Button(btn_frame, text='▶️ Run Algorithm', command=self.run_algorithm,
                 bg='#4CAF50', fg='white', padx=8).pack(side=tk.LEFT, padx=2)
        tk.Button(btn_frame, text='🗑️ Clear', command=self.clear_all,
                 bg='#f44336', fg='white', padx=8).pack(side=tk.LEFT, padx=2)
        
        
        right = tk.Frame(middle, bg='#f0f0f0')
        right.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(10, 0))
        
        tk.Label(right, text='📊 Results & Analysis:', bg='#f0f0f0',
                font=('Arial', 10, 'bold')).pack(anchor='w')
        
        self.result_box = scrolledtext.ScrolledText(right, width=50, height=15,
                                                    font=('Courier', 9), bg='#fffef0')
        self.result_box.pack(fill=tk.BOTH, expand=False, pady=5)
        
        
        self.progress = ttk.Progressbar(right, mode='indeterminate', length=300)
        self.progress.pack(pady=5)
        
        
        if HAS_MATPLOTLIB:
            tk.Label(right, text='📈 Visualization:', bg='#f0f0f0',
                    font=('Arial', 10, 'bold')).pack(anchor='w', pady=(8, 0))
            self.fig, self.ax = plt.subplots(figsize=(5.5, 4))
            self.canvas = FigureCanvasTkAgg(self.fig, master=right)
            self.canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True)
        else:
            tk.Label(right, text='⚠️ Install matplotlib for visualizations',
                    bg='#f0f0f0', fg='#666').pack(pady=20)
        
    
        footer = tk.Frame(self.master, bg='#e0e0e0', relief=tk.SUNKEN, bd=1)
        footer.pack(fill=tk.X, side=tk.BOTTOM)
        
        self.status_label = tk.Label(footer, text='Ready to process files', 
                                     anchor='w', bg='#e0e0e0', font=('Arial', 9))
        self.status_label.pack(fill=tk.X, padx=5, pady=3)

    def browse_file(self):
        """Open file dialog to select input file"""
        filename = filedialog.askopenfilename(
            initialdir=INPUT_DIR,
            title='Select Input File',
            filetypes=(('Text Files', '*.txt'), ('All files', '*.*'))
        )
        if filename:
            self.file_entry.delete(0, tk.END)
            self.file_entry.insert(0, filename)
            self.load_file_to_box(filename)

    def load_file_to_box(self, filepath):
        """Load file contents into display box"""
        try:
            with open(filepath, 'r') as f:
                content = f.read()
            self.content_box.delete('1.0', tk.END)
            self.content_box.insert(tk.END, content)
            self.status(f'📂 Loaded: {os.path.basename(filepath)}')
        except Exception as e:
            messagebox.showerror('Error', f'Could not open file: {e}')

    def detect_and_load(self):
        """Detect file type and load appropriate data"""
        path = self.file_entry.get().strip()
        if not path:
            messagebox.showinfo('No File', 'Please select a file first')
            return
        
        if not os.path.exists(path):
            messagebox.showerror('Not Found', 'File does not exist')
            return
        
        try:
            ftype = detect_file_type(path)
            self.loaded_type = ftype
            
            self.result_box.delete('1.0', tk.END)
            
            if ftype == 'points':
                pts = read_points_file(path)
                self.loaded_points = pts
                self.loaded_ints = None
                
                self.result_box.insert(tk.END, '═' * 50 + '\n')
                self.result_box.insert(tk.END, '  DETECTED: POINTS FILE\n')
                self.result_box.insert(tk.END, '═' * 50 + '\n\n')
                self.result_box.insert(tk.END, f'  Total Points: {len(pts)}\n')
                self.result_box.insert(tk.END, f'  Algorithm: Closest Pair (Divide & Conquer)\n')
                self.result_box.insert(tk.END, f'  Time Complexity: O(n log n)\n')
                self.result_box.insert(tk.END, f'  Space Complexity: O(n)\n\n')
                
                self.status(f'✓ Detected: {len(pts)} points')
                
                if HAS_MATPLOTLIB:
                    self.plot_points(pts, show_closest=None)
                    
            elif ftype == 'integers':
                a, b = read_integers_file(path)
                self.loaded_ints = (a, b)
                self.loaded_points = None
                
                self.result_box.insert(tk.END, '═' * 50 + '\n')
                self.result_box.insert(tk.END, '  DETECTED: INTEGERS FILE\n')
                self.result_box.insert(tk.END, '═' * 50 + '\n\n')
                self.result_box.insert(tk.END, f'  Number 1 Digits: {len(a)}\n')
                self.result_box.insert(tk.END, f'  Number 2 Digits: {len(b)}\n')
                self.result_box.insert(tk.END, f'  Algorithm: Karatsuba Multiplication\n')
                self.result_box.insert(tk.END, f'  Time Complexity: O(n^1.585)\n')
                self.result_box.insert(tk.END, f'  Space Complexity: O(n log n)\n\n')
                
                self.status(f'✓ Detected: integers ({len(a)}, {len(b)} digits)')
                
                if HAS_MATPLOTLIB:
                    self.plot_karatsuba_initial(a, b)
                
        except Exception as e:
            messagebox.showerror('Error', f'Failed to parse file: {e}')

    def run_algorithm(self):
        """Execute the appropriate algorithm based on file type"""
        if self.is_running:
            messagebox.showinfo('Running', 'Algorithm is already running')
            return
        
        path = self.file_entry.get().strip()
        if not path or not os.path.exists(path):
            messagebox.showerror('Error', 'Please select a valid file first')
            return
        
        
        thread = threading.Thread(target=self._run_algorithm_thread, args=(path,))
        thread.daemon = True
        thread.start()

    def _run_algorithm_thread(self, path):
        """Thread function for running algorithm"""
        self.is_running = True
        self.progress.start(10)
        
        try:
            ftype = detect_file_type(path)
            
            if ftype == 'points':
                self._run_closest_pair(path)
            elif ftype == 'integers':
                self._run_karatsuba(path)
                
        except Exception as e:
            self.master.after(0, lambda: messagebox.showerror('Error', str(e)))
        finally:
            self.is_running = False
            self.progress.stop()

    def _run_closest_pair(self, path):
        """Execute closest pair algorithm"""
        try:
            pts = read_points_file(path)
            n = len(pts)
            
            def update_ui():
                self.result_box.delete('1.0', tk.END)
                self.result_box.insert(tk.END, '🔄 Running Closest Pair Algorithm...\n\n')
                self.result_box.insert(tk.END, f'Input Size: {n} points\n')
                self.result_box.insert(tk.END, f'Expected Complexity: O({n} log {n})\n\n')
            
            self.master.after(0, update_ui)
            
            start = time.time()
            d, pair = closest_pair(pts)
            elapsed = time.time() - start
            
            def show_results():
                self.result_box.insert(tk.END, '─' * 50 + '\n')
                self.result_box.insert(tk.END, '✅ ALGORITHM COMPLETED\n')
                self.result_box.insert(tk.END, '─' * 50 + '\n\n')
                self.result_box.insert(tk.END, f'Closest Pair Found:\n')
                self.result_box.insert(tk.END, f'  Point 1: ({pair[0][0]:.3f}, {pair[0][1]:.3f})\n')
                self.result_box.insert(tk.END, f'  Point 2: ({pair[1][0]:.3f}, {pair[1][1]:.3f})\n\n')
                self.result_box.insert(tk.END, f'Minimum Distance: {d:.6f}\n')
                self.result_box.insert(tk.END, f'Execution Time: {elapsed:.6f} seconds\n')
                self.result_box.insert(tk.END, f'Operations: ~{n * math.log2(n):.0f} (theoretical)\n')
                
                self.status(f'✓ Completed in {elapsed:.3f}s')
                
                if HAS_MATPLOTLIB:
                    self.plot_points(pts, show_closest=(pair, d))
            
            self.master.after(0, show_results)
            
        except Exception as e:
            self.master.after(0, lambda: messagebox.showerror('Error', str(e)))

    def _run_karatsuba(self, path):
        """Execute Karatsuba multiplication"""
        try:
            a, b = read_integers_file(path)
            n = max(len(a), len(b))
            
            def update_ui():
                self.result_box.delete('1.0', tk.END)
                self.result_box.insert(tk.END, '🔄 Running Karatsuba Multiplication...\n\n')
                self.result_box.insert(tk.END, f'Number 1: {len(a)} digits\n')
                self.result_box.insert(tk.END, f'Number 2: {len(b)} digits\n')
                self.result_box.insert(tk.END, f'Expected Complexity: O(n^1.585)\n\n')
            
            self.master.after(0, update_ui)
            
            start = time.time()
            product = karatsuba_multiply(a, b)
            elapsed = time.time() - start
            
            
            standard_ops = len(a) * len(b)
            karatsuba_ops = n ** 1.585
            
            def show_results():
                self.result_box.insert(tk.END, '─' * 50 + '\n')
                self.result_box.insert(tk.END, '✅ MULTIPLICATION COMPLETED\n')
                self.result_box.insert(tk.END, '─' * 50 + '\n\n')
                self.result_box.insert(tk.END, f'Result Digits: {len(product)}\n')
                self.result_box.insert(tk.END, f'Execution Time: {elapsed:.6f} seconds\n\n')
                
                self.result_box.insert(tk.END, 'Performance Comparison:\n')
                self.result_box.insert(tk.END, f'  Standard O(n²): ~{standard_ops:,} ops\n')
                self.result_box.insert(tk.END, f'  Karatsuba O(n^1.585): ~{karatsuba_ops:,.0f} ops\n')
                self.result_box.insert(tk.END, f'  Speedup: {standard_ops/karatsuba_ops:.2f}x faster\n\n')
                
                # Show partial product
                show_len = 200
                if len(product) > show_len * 2:
                    self.result_box.insert(tk.END, f'Product (first {show_len} digits):\n')
                    self.result_box.insert(tk.END, f'{product[:show_len]}...\n\n')
                    self.result_box.insert(tk.END, f'(last {show_len} digits):\n')
                    self.result_box.insert(tk.END, f'...{product[-show_len:]}\n')
                else:
                    self.result_box.insert(tk.END, f'Product:\n{product}\n')
                
                self.status(f'✓ Completed in {elapsed:.3f}s')
                
                if HAS_MATPLOTLIB:
                    self.plot_karatsuba_result(a, b, product)
            
            self.master.after(0, show_results)
            
        except Exception as e:
            self.master.after(0, lambda: messagebox.showerror('Error', str(e)))

    def plot_points(self, pts, show_closest=None):
        """Plot points with optional closest pair highlighted"""
        if not HAS_MATPLOTLIB:
            return
        
        self.ax.clear()
        xs = [p[0] for p in pts]
        ys = [p[1] for p in pts]
        
        if show_closest:
            (pair, d) = show_closest
            p1, p2 = pair
            
            
            other_points = [p for p in pts if p != p1 and p != p2]
            if other_points:
                other_xs = [p[0] for p in other_points]
                other_ys = [p[1] for p in other_points]
                self.ax.scatter(other_xs, other_ys, s=25, alpha=0.5, c='#2196F3', 
                              label='All points', edgecolors='#1976D2', linewidths=0.5)
            
            # Draw line between closest pair
            self.ax.plot([p1[0], p2[0]], [p1[1], p2[1]], 
                        color='#FF5722', linewidth=2.5, label=f'Min distance: {d:.2f}', zorder=4)
            
           
            self.ax.scatter([p1[0]], [p1[1]], 
                           color='#4CAF50', s=150, zorder=5, edgecolors='#2E7D32', 
                           linewidths=2.5, marker='*', label='Point P1')
            
            
            self.ax.scatter([p2[0]], [p2[1]], 
                           color='#F44336', s=150, zorder=5, edgecolors='#C62828', 
                           linewidths=2.5, marker='*', label='Point P2')
            
            
            offset = (max(xs) - min(xs)) * 0.02
            self.ax.text(p1[0] + offset, p1[1], f'  P1({p1[0]:.1f}, {p1[1]:.1f})', 
                        fontsize=8, color='#2E7D32', fontweight='bold',
                        bbox=dict(boxstyle='round,pad=0.3', facecolor='#C8E6C9', alpha=0.8, edgecolor='#2E7D32'))
            self.ax.text(p2[0] + offset, p2[1], f'  P2({p2[0]:.1f}, {p2[1]:.1f})', 
                        fontsize=8, color='#C62828', fontweight='bold',
                        bbox=dict(boxstyle='round,pad=0.3', facecolor='#FFCDD2', alpha=0.8, edgecolor='#C62828'))
            
            self.ax.legend(loc='upper right', fontsize=8, framealpha=0.9)
        else:
           
            self.ax.scatter(xs, ys, s=25, alpha=0.5, c='#2196F3', 
                          label='All points', edgecolors='#1976D2', linewidths=0.5)
            self.ax.legend(loc='upper right', fontsize=8, framealpha=0.9)
        
        self.ax.set_title(f'Point Distribution (n={len(pts)})', fontsize=11, fontweight='bold')
        self.ax.set_xlabel('X coordinate', fontsize=9)
        self.ax.set_ylabel('Y coordinate', fontsize=9)
        self.ax.grid(True, alpha=0.3, linestyle='--')
        
        self.fig.tight_layout()
        self.canvas.draw()

    def plot_karatsuba_initial(self, a, b):
        """Plot Karatsuba algorithm visualization before execution"""
        if not HAS_MATPLOTLIB:
            return
        
        self.ax.clear()
        self.ax.set_xlim(0, 10)
        self.ax.set_ylim(0, 10)
        self.ax.axis('off')
        
         
        self.ax.text(5, 9.2, 'Karatsuba Multiplication Algorithm', ha='center', 
                    fontsize=13, fontweight='bold', color='#1976D2')
        
         
        self.ax.text(5, 8.2, f'Input: {len(a)} × {len(b)} digits', ha='center', fontsize=10,
                    bbox=dict(boxstyle='round,pad=0.5', facecolor='#E3F2FD', edgecolor='#1976D2', linewidth=2))
        
         
        self.ax.text(5, 7.2, 'Divide & Conquer Strategy', ha='center', fontsize=9, 
                    style='italic', color='#424242')
        
         
        self.ax.text(5, 6.4, '① Split each number in half', ha='center', fontsize=9,
                    bbox=dict(boxstyle='round,pad=0.4', facecolor='#FFF9C4', edgecolor='#F57C00'))
        
         
        self.ax.add_patch(plt.Rectangle((1.5, 5.2), 3, 0.6, facecolor='#BBDEFB', edgecolor='#1976D2', linewidth=1.5))
        self.ax.text(3, 5.5, f'Number 1: a | b', ha='center', fontsize=8, fontweight='bold')
        
        self.ax.add_patch(plt.Rectangle((5.5, 5.2), 3, 0.6, facecolor='#BBDEFB', edgecolor='#1976D2', linewidth=1.5))
        self.ax.text(7, 5.5, f'Number 2: c | d', ha='center', fontsize=8, fontweight='bold')
        
         
        self.ax.text(5, 4.4, '② Compute 3 products (not 4!)', ha='center', fontsize=9,
                    bbox=dict(boxstyle='round,pad=0.4', facecolor='#FFF9C4', edgecolor='#F57C00'))
        
        y = 3.2
         
        self.ax.add_patch(plt.Rectangle((0.5, y), 2.5, 0.8, facecolor='#C8E6C9', 
                                       edgecolor='#388E3C', linewidth=2))
        self.ax.text(1.75, y+0.4, 'ac\n(high×high)', ha='center', fontsize=8, fontweight='bold')
        
         
        self.ax.add_patch(plt.Rectangle((3.75, y), 2.5, 0.8, facecolor='#FFF59D', 
                                       edgecolor='#F57C00', linewidth=2))
        self.ax.text(5, y+0.4, '(a+b)(c+d)\n(cross term)', ha='center', fontsize=8, fontweight='bold')
        
         
        self.ax.add_patch(plt.Rectangle((7, y), 2.5, 0.8, facecolor='#FFCCBC', 
                                       edgecolor='#D84315', linewidth=2))
        self.ax.text(8.25, y+0.4, 'bd\n(low×low)', ha='center', fontsize=8, fontweight='bold')
        
         
        self.ax.text(5, 2.0, '③ Combine results', ha='center', fontsize=9,
                    bbox=dict(boxstyle='round,pad=0.4', facecolor='#FFF9C4', edgecolor='#F57C00'))
        
        self.ax.text(5, 1.3, 'Result = ac·10²ᵐ + [(a+b)(c+d) - ac - bd]·10ᵐ + bd', 
                    ha='center', fontsize=8, style='italic',
                    bbox=dict(boxstyle='round,pad=0.4', facecolor='#E1F5E1', edgecolor='#4CAF50', linewidth=1.5))
        
         
        self.ax.text(5, 0.5, 'Time: O(n¹·⁵⁸⁵) vs O(n²) standard multiplication', 
                    ha='center', fontsize=8, color='#1976D2', fontweight='bold')
        self.ax.text(5, 0.1, 'Saves ~40% operations for large numbers!', 
                    ha='center', fontsize=7, style='italic', color='#388E3C')
        
        self.fig.tight_layout()
        self.canvas.draw()

    def plot_karatsuba_result(self, a, b, product):
        """Plot Karatsuba algorithm visualization after execution"""
        if not HAS_MATPLOTLIB:
            return
        
        self.ax.clear()
        self.ax.set_xlim(0, 10)
        self.ax.set_ylim(0, 10)
        self.ax.axis('off')
        
         
        self.ax.text(5, 9.5, 'Karatsuba Multiplication', ha='center', 
                    fontsize=14, fontweight='bold', color='#000000')
        
        
        self.ax.add_patch(plt.Rectangle((3, 8.3), 4, 0.6, facecolor='#ADD8E6', 
                                       edgecolor='#000000', linewidth=1.5))
        self.ax.text(5, 8.6, f'{len(a)} × {len(b)} digits', ha='center', va='center',
                    fontsize=10, fontweight='bold')
        
        
        self.ax.text(5, 7.7, 'Split each number in half', ha='center', 
                    fontsize=8, style='italic', color='#000000')
        
         
        arrow_props = dict(arrowstyle='->', lw=1.5, color='#000000')
        self.ax.annotate('', xy=(2, 6.5), xytext=(4, 8.0), arrowprops=arrow_props)
        self.ax.annotate('', xy=(5, 6.5), xytext=(5, 8.0), arrowprops=arrow_props)
        self.ax.annotate('', xy=(8, 6.5), xytext=(6, 8.0), arrowprops=arrow_props)
        
        
        y_boxes = 6.0
        
         
        self.ax.add_patch(plt.Rectangle((0.8, y_boxes), 2.4, 0.9, facecolor='#90EE90', 
                                       edgecolor='#000000', linewidth=1.5))
        self.ax.text(2, y_boxes+0.6, 'ac', ha='center', va='center', fontsize=10, fontweight='bold')
        self.ax.text(2, y_boxes+0.25, '(high×high)', ha='center', va='center', fontsize=7)
        
         
        self.ax.add_patch(plt.Rectangle((3.8, y_boxes), 2.4, 0.9, facecolor='#FFFF99', 
                                       edgecolor='#000000', linewidth=1.5))
        self.ax.text(5, y_boxes+0.6, '(a+b)(c+d)', ha='center', va='center', fontsize=9, fontweight='bold')
        self.ax.text(5, y_boxes+0.25, '(cross)', ha='center', va='center', fontsize=7)
        
        
        self.ax.add_patch(plt.Rectangle((6.8, y_boxes), 2.4, 0.9, facecolor='#FFB6C6', 
                                       edgecolor='#000000', linewidth=1.5))
        self.ax.text(8, y_boxes+0.6, 'bd', ha='center', va='center', fontsize=10, fontweight='bold')
        self.ax.text(8, y_boxes+0.25, '(low×low)', ha='center', va='center', fontsize=7)
         
         
        self.ax.add_patch(plt.Rectangle((1.5, 4.3), 7, 0.7, facecolor='#FFA500', 
                                       edgecolor='#000000', linewidth=1.5))
        self.ax.text(5, 4.65, 'Combine: ac·10^2m + (cross)·10^m + bd', ha='center', 
                    va='center', fontsize=9, fontweight='bold', color='#000000')
        
         
        self.ax.annotate('', xy=(2, 4.9), xytext=(2, 5.8), arrowprops=arrow_props)
        self.ax.annotate('', xy=(5, 4.9), xytext=(5, 5.8), arrowprops=arrow_props)
        self.ax.annotate('', xy=(8, 4.9), xytext=(8, 5.8), arrowprops=arrow_props)
        
         
        self.ax.annotate('', xy=(5, 3.3), xytext=(5, 4.2), 
                        arrowprops=dict(arrowstyle='->', lw=2, color='#000000'))
        
        
        self.ax.add_patch(plt.Rectangle((2.5, 2.5), 5, 0.7, facecolor='#90EE90', 
                                       edgecolor='#000000', linewidth=1.5))
        self.ax.text(5, 2.85, f'Result: {len(product)} digits', ha='center', va='center',
                    fontsize=10, fontweight='bold', color='#000000')
        
         
        self.ax.text(5, 1.8, '3 recursive calls instead of 4', ha='center', 
                    fontsize=9, style='italic', color='#000000')
        self.ax.text(5, 1.3, 'Time: O(n^1.585) vs O(n^2) standard', ha='center', 
                    fontsize=9, color='#000000')
        
        self.fig.tight_layout()
        self.canvas.draw()

    def generate_inputs(self):
        """Generate all input files"""
        self.status('⚙️ Generating input files...')
        try:
            total = generate_all_inputs()
            msg = f'Successfully generated {total} input files!\n\n'
            msg += f'Location: {os.path.abspath(INPUT_DIR)}\n\n'
            msg += 'Files created:\n'
            msg += '  • 10 point files (120-300 points each)\n'
            msg += '  • 10 integer files (120-500 digits each)'
            messagebox.showinfo('Generation Complete', msg)
            self.status('✓ Input files generated successfully')
        except Exception as e:
            messagebox.showerror('Error', f'Failed to generate files: {e}')

    def clear_all(self):
        """Clear all display boxes"""
        self.content_box.delete('1.0', tk.END)
        self.result_box.delete('1.0', tk.END)
        self.file_entry.delete(0, tk.END)
        self.loaded_type = None
        self.loaded_points = None
        self.loaded_ints = None
        
        if HAS_MATPLOTLIB:
            self.ax.clear()
            self.ax.set_title('No data loaded')
            self.canvas.draw()
        
        self.status('Cleared all data')

    def status(self, text):
        """Update status bar"""
        self.status_label.config(text=text)



def main():
    """Main function to launch the application"""
    root = tk.Tk()
    app = App(root)
    
    root.update_idletasks()
    width = root.winfo_width()
    height = root.winfo_height()
    x = (root.winfo_screenwidth() // 2) - (width // 2)
    y = (root.winfo_screenheight() // 2) - (height // 2)
    root.geometry(f'{width}x{height}+{x}+{y}')
    
    root.mainloop()

if __name__ == '__main__':
    main()