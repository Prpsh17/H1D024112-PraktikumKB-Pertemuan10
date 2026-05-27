import tkinter as tk
from tkinter import ttk, messagebox
import time

# Import backend modules
from inisialisasi import inisialisasi_populasi
from fitness import hitung_fitness, UKURAN, KEUNTUNGAN
from seleksi import seleksi_pasangan
from crossover import crossover_uniform
from mutasi import mutasi_swap

# PREMIUM PALETTE (Dark Dashboard)
BG_MAIN = "#0b0f19"         # Deep Space / Cyberpunk Dark
BG_CARD = "#151b2d"         # Slate Dark Card
FG_MAIN = "#f8fafc"         # Slate Light Text
FG_MUTED = "#94a3b8"        # Gray Text
ACCENT_BLUE = "#38bdf8"     # Cyan / Light Blue
ACCENT_GREEN = "#10b981"    # Emerald Green
ACCENT_RED = "#ef4444"      # Rose Red
BORDER_COLOR = "#222d4a"    # Soft Card Border
BG_CONSOLE = "#070a13"      # Pure Dark Console

class GeneticAlgorithmGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("KB Pertemuan 10 - Knapsack Genetic Algorithm Dashboard")
        self.root.geometry("960x630")
        self.root.configure(bg=BG_MAIN)
        self.root.resizable(False, False)
        
        # UI state variables
        self.is_running = False
        
        # Styles
        self.setup_styles()
        self.setup_ui()
        
    def setup_styles(self):
        self.style = ttk.Style()
        self.style.theme_use('clam')
        
        # Configure scrollbar styles
        self.style.configure("Vertical.TScrollbar", 
                             gripcount=0, 
                             background="#1e293b", 
                             darkcolor="#0f172a", 
                             lightcolor="#0f172a", 
                             troughcolor=BG_CONSOLE, 
                             bordercolor="#1e293b")
        
    def setup_ui(self):
        # 1. Header Area
        header_frame = tk.Frame(self.root, bg=BG_MAIN, padx=25, pady=10)
        header_frame.pack(side='top', fill='x')
        
        # Glow Effect Title
        title_lbl = tk.Label(header_frame, text="GENETIC ALGORITHM OPTIMIZATION DASHBOARD", 
                             font=('Segoe UI', 16, 'bold'), fg=ACCENT_BLUE, bg=BG_MAIN)
        title_lbl.pack(anchor='w')
        
        sub_lbl = tk.Label(header_frame, text=f"NIM: H1D024112 | Tournament Selection, Uniform Crossover, Swap Mutation", 
                           font=('Segoe UI', 9), fg=FG_MUTED, bg=BG_MAIN)
        sub_lbl.pack(anchor='w', pady=(2, 0))
        
        # Divider Line
        divider = tk.Frame(header_frame, height=2, bg=BORDER_COLOR)
        divider.pack(fill='x', pady=(10, 0))
        
        # 3. Premium Interactive Button (Bottom / Locked at the bottom)
        btn_panel = tk.Frame(self.root, bg=BG_MAIN)
        btn_panel.pack(side='bottom', fill='x', padx=25, pady=(5, 15))
        
        self.run_btn = tk.Label(btn_panel, text="JALANKAN ALGORITMA GENETIKA (LIVE STREAM)", 
                                font=('Segoe UI', 10, 'bold'), bg=ACCENT_BLUE, fg="#040815",
                                height=2, cursor="hand2")
        self.run_btn.pack(fill='x')
        
        # Interactive hover styling
        self.run_btn.bind("<Enter>", lambda e: self.run_btn.config(bg="#7dd3fc"))
        self.run_btn.bind("<Leave>", lambda e: self.run_btn.config(bg=ACCENT_BLUE))
        self.run_btn.bind("<Button-1>", lambda e: self.trigger_algorithm())
        
        # 2. Main Body (Grid Layout - taking remaining middle space)
        body = tk.Frame(self.root, bg=BG_MAIN, padx=25, pady=5)
        body.pack(fill='both', expand=True)
        
        # Left Panel (Inputs & Item Tables)
        left_panel = tk.Frame(body, bg=BG_MAIN, width=350)
        left_panel.pack(side='left', fill='both', padx=(0, 15))
        left_panel.pack_propagate(False)
        
        # Left Card 1: Configuration Parameters
        config_card = tk.Frame(left_panel, bg=BG_CARD, highlightbackground=BORDER_COLOR, highlightthickness=1, bd=0)
        config_card.pack(fill='x', pady=(0, 15))
        
        title_conf = tk.Label(config_card, text="⚙️ PARAMETER KONFIGURASI", font=('Segoe UI', 10, 'bold'), fg=FG_MAIN, bg=BG_CARD)
        title_conf.pack(anchor='w', padx=15, pady=(12, 10))
        
        form_frame = tk.Frame(config_card, bg=BG_CARD)
        form_frame.pack(fill='x', padx=15, pady=(0, 15))
        
        # Form field generator helper
        self.fields = {}
        params = [
            ("Ukuran Gudang (Kapasitas):", "capacity", "15"),
            ("Ukuran Populasi (Pop Size):", "pop_size", "10"),
            ("Jumlah Generasi:", "generations", "20"),
            ("Probabilitas Crossover (pc):", "pc", "0.8"),
            ("Probabilitas Mutasi (pm):", "pm", "0.1")
        ]
        
        for idx, (label_text, var_name, default_val) in enumerate(params):
            lbl = tk.Label(form_frame, text=label_text, font=('Segoe UI', 9), fg=FG_MUTED, bg=BG_CARD, anchor='w')
            lbl.grid(row=idx, column=0, sticky='w', pady=6)
            
            var = tk.StringVar(value=default_val)
            self.fields[var_name] = var
            
            entry = tk.Entry(form_frame, textvariable=var, font=('Segoe UI', 9, 'bold'), 
                             bg=BG_MAIN, fg=ACCENT_BLUE, insertbackground=FG_MAIN,
                             bd=1, relief='solid', width=10, justify='center')
            # Custom soft border highlight for entry
            entry.config(highlightbackground=BORDER_COLOR, highlightcolor=ACCENT_BLUE, highlightthickness=1)
            entry.grid(row=idx, column=1, sticky='e', pady=6)
            
        # Left Card 2: Items Table
        items_card = tk.Frame(left_panel, bg=BG_CARD, highlightbackground=BORDER_COLOR, highlightthickness=1, bd=0)
        items_card.pack(fill='both', expand=True, pady=(0, 10))
        
        title_items = tk.Label(items_card, text="📦 DAFTAR BARANG YANG TERSEDIA", font=('Segoe UI', 10, 'bold'), fg=FG_MAIN, bg=BG_CARD)
        title_items.pack(anchor='w', padx=15, pady=(12, 10))
        
        table_frame = tk.Frame(items_card, bg=BG_CARD)
        table_frame.pack(fill='both', expand=True, padx=15, pady=(0, 15))
        
        # Table Header
        header_table = tk.Frame(table_frame, bg=BORDER_COLOR, height=28)
        header_table.pack(fill='x', pady=(0, 4))
        header_table.pack_propagate(False)
        
        tk.Label(header_table, text="Barang", font=('Segoe UI', 8, 'bold'), fg=FG_MAIN, bg=BORDER_COLOR, width=10, anchor='w', padx=5).pack(side='left')
        tk.Label(header_table, text="Keuntungan", font=('Segoe UI', 8, 'bold'), fg=FG_MAIN, bg=BORDER_COLOR, width=12, anchor='center').pack(side='left')
        tk.Label(header_table, text="Ukuran", font=('Segoe UI', 8, 'bold'), fg=FG_MAIN, bg=BORDER_COLOR, width=10, anchor='center').pack(side='left')
        
        # Table rows with alternative backgrounds
        for i in range(5):
            row_bg = "#1a2238" if i % 2 == 0 else "#151b2d"
            row_frame = tk.Frame(table_frame, bg=row_bg, height=28)
            row_frame.pack(fill='x', pady=1)
            row_frame.pack_propagate(False)
            
            tk.Label(row_frame, text=f"Barang {i+1}", font=('Segoe UI', 9), fg=FG_MAIN, bg=row_bg, width=10, anchor='w', padx=5).pack(side='left')
            tk.Label(row_frame, text=f"{KEUNTUNGAN[i]}", font=('Segoe UI', 9), fg=ACCENT_GREEN, bg=row_bg, width=12, anchor='center').pack(side='left')
            tk.Label(row_frame, text=f"{UKURAN[i]}", font=('Segoe UI', 9), fg=FG_MUTED, bg=row_bg, width=10, anchor='center').pack(side='left')
            
        # Right Panel (Visual Graph, Text Console, Results Output)
        right_panel = tk.Frame(body, bg=BG_MAIN)
        right_panel.pack(side='right', fill='both', expand=True)
        
        # Right Card 1: Graph Visualization (Canvas)
        graph_card = tk.Frame(right_panel, bg=BG_CARD, highlightbackground=BORDER_COLOR, highlightthickness=1, bd=0)
        graph_card.pack(fill='x', pady=(0, 15))
        
        title_graph = tk.Label(graph_card, text="📈 GRAFIK EVOLUSI FITNESS REAL-TIME", font=('Segoe UI', 10, 'bold'), fg=FG_MAIN, bg=BG_CARD)
        title_graph.pack(anchor='w', padx=15, pady=(10, 5))
        
        # Draw the plot canvas
        self.canvas_width = 540
        self.canvas_height = 130
        self.chart_canvas = tk.Canvas(graph_card, bg=BG_CONSOLE, highlightbackground=BORDER_COLOR, 
                                      highlightthickness=1, width=self.canvas_width, height=self.canvas_height)
        self.chart_canvas.pack(fill='x', padx=15, pady=(0, 12))
        self.draw_empty_chart()
        
        # Right Card 2: Terminal Console & Results Card (Split into two columns)
        bottom_split = tk.Frame(right_panel, bg=BG_MAIN)
        bottom_split.pack(fill='both', expand=True, pady=(0, 10))
        
        # Console Card (Left in split)
        console_card = tk.Frame(bottom_split, bg=BG_CARD, highlightbackground=BORDER_COLOR, highlightthickness=1, bd=0)
        console_card.pack(side='left', fill='both', expand=True, padx=(0, 10))
        
        title_console = tk.Label(console_card, text="💻 TERMINAL PROSES EVOLUSI", font=('Segoe UI', 9, 'bold'), fg=FG_MAIN, bg=BG_CARD)
        title_console.pack(anchor='w', padx=12, pady=(10, 5))
        
        console_inner = tk.Frame(console_card, bg=BG_CONSOLE)
        console_inner.pack(fill='both', expand=True, padx=12, pady=(0, 12))
        
        self.console_text = tk.Text(console_inner, bg=BG_CONSOLE, fg=ACCENT_BLUE, font=('Consolas', 9),
                                    padx=8, pady=8, relief='flat', bd=0, insertbackground=FG_MAIN)
        self.console_text.pack(side='left', fill='both', expand=True)
        
        scrollbar = ttk.Scrollbar(console_inner, orient='vertical', command=self.console_text.yview, style="Vertical.TScrollbar")
        scrollbar.pack(side='right', fill='y')
        self.console_text.configure(yscrollcommand=scrollbar.set)
        
        # Results Display Card (Right in split)
        results_card = tk.Frame(bottom_split, bg=BG_CARD, width=220, highlightbackground=BORDER_COLOR, highlightthickness=1, bd=0)
        results_card.pack(side='right', fill='both')
        results_card.pack_propagate(False)
        
        title_res = tk.Label(results_card, text="🏆 RINGKASAN TERBAIK", font=('Segoe UI', 9, 'bold'), fg=FG_MAIN, bg=BG_CARD)
        title_res.pack(anchor='w', padx=12, pady=(10, 10))
        
        res_content = tk.Frame(results_card, bg=BG_CARD)
        res_content.pack(fill='both', expand=True, padx=12)
        
        # Kromosom
        tk.Label(res_content, text="Kromosom Terbaik:", font=('Segoe UI', 8), fg=FG_MUTED, bg=BG_CARD).pack(anchor='w')
        self.best_chrom_lbl = tk.Label(res_content, text="-", font=('Consolas', 11, 'bold'), fg=FG_MAIN, bg=BG_CARD)
        self.best_chrom_lbl.pack(anchor='w', pady=(0, 10))
        
        # Barang Dibeli
        tk.Label(res_content, text="Barang Dibeli:", font=('Segoe UI', 8), fg=FG_MUTED, bg=BG_CARD).pack(anchor='w')
        self.selected_items_lbl = tk.Label(res_content, text="-", font=('Segoe UI', 9, 'bold'), fg=ACCENT_BLUE, bg=BG_CARD, wraplength=190, justify='left')
        self.selected_items_lbl.pack(anchor='w', pady=(0, 10))
        
        # Keuntungan
        tk.Label(res_content, text="Total Keuntungan:", font=('Segoe UI', 8), fg=FG_MUTED, bg=BG_CARD).pack(anchor='w')
        self.total_profit_lbl = tk.Label(res_content, text="-", font=('Segoe UI', 12, 'bold'), fg=ACCENT_GREEN, bg=BG_CARD)
        self.total_profit_lbl.pack(anchor='w', pady=(0, 10))
        
        # Ukuran
        tk.Label(res_content, text="Total Ukuran Gudang:", font=('Segoe UI', 8), fg=FG_MUTED, bg=BG_CARD).pack(anchor='w')
        self.total_size_lbl = tk.Label(res_content, text="-", font=('Segoe UI', 10, 'bold'), fg=FG_MAIN, bg=BG_CARD)
        self.total_size_lbl.pack(anchor='w', pady=(0, 10))
        
        # Glowing Success Status Pill
        self.status_lbl = tk.Label(res_content, text="BELUM DIJALANKAN", 
                                   font=('Segoe UI', 8, 'bold'), bg="#1e293b", fg=FG_MUTED,
                                   padx=12, pady=5, relief='flat')
        self.status_lbl.pack(fill='x', pady=(5, 12))
        
    def draw_empty_chart(self):
        self.chart_canvas.delete("all")
        # Draw background coordinate lines
        for y_step in range(4):
            val_y = self.canvas_height - 15 - (y_step * 33)
            self.chart_canvas.create_line(45, val_y, self.canvas_width - 15, val_y, fill="#131a2b", dash=(3,5))
            # Y labels
            y_lbl = str(int((y_step / 3.0) * 125))
            self.chart_canvas.create_text(25, val_y, text=y_lbl, fill=FG_MUTED, font=('Segoe UI', 7))
            
        # Draw left line axis
        self.chart_canvas.create_line(45, 10, 45, self.canvas_height - 15, fill="#222d4a")
        self.chart_canvas.create_line(45, self.canvas_height - 15, self.canvas_width - 15, self.canvas_height - 15, fill="#222d4a")
        
        # Placeholder text
        self.chart_canvas.create_text(self.canvas_width//2, self.canvas_height//2, 
                                      text="Siklus Evolusi Belum Dimulai", fill=FG_MUTED, font=('Segoe UI', 9, 'italic'), tags="placeholder")

    def write_log(self, message):
        self.console_text.insert(tk.END, message + "\n")
        self.console_text.see(tk.END)
        self.root.update_idletasks()
        
    def trigger_algorithm(self):
        if self.is_running:
            return
        self.is_running = True
        self.run_btn.config(bg="#1e293b", fg=FG_MUTED, text="OPTIMASI SEDANG BERJALAN...")
        self.run_algorithm_live()
        
    def run_algorithm_live(self):
        # 1. Reset visual indicators
        self.console_text.delete('1.0', tk.END)
        self.chart_canvas.delete("all")
        self.draw_empty_chart()
        self.chart_canvas.delete("placeholder")
        
        self.status_lbl.config(text="SEDANG BERJALAN...", bg='#854d0e', fg='#fef08a')
        self.best_chrom_lbl.config(text="-")
        self.selected_items_lbl.config(text="-")
        self.total_profit_lbl.config(text="-")
        self.total_size_lbl.config(text="-")
        
        try:
            # Parse parameters
            max_capacity = int(self.fields["capacity"].get())
            pop_size = int(self.fields["pop_size"].get())
            generations = int(self.fields["generations"].get())
            pc = float(self.fields["pc"].get())
            pm = float(self.fields["pm"].get())
            chromosome_len = 5
            
            # Update fitness limit
            import fitness
            fitness.UKURAN_MAKSIMAL = max_capacity
            
        except ValueError:
            messagebox.showerror("Error Input", "Mohon isi semua bidang parameter dengan format angka yang tepat!")
            self.reset_btn_state()
            return
            
        # Logging initial parameters
        self.write_log("⚡ MEMULAI ALGORITMA GENETIKA (OPTIMASI GUDANG) ⚡")
        self.write_log(f"-> Metode Seleksi : Tournament Selection (TS)")
        self.write_log(f"-> Metode Crossover: Uniform Crossover (pc = {pc})")
        self.write_log(f"-> Metode Mutasi   : Swap Mutation (pm = {pm})")
        self.write_log(f"-> Pop Size        : {pop_size} | Generasi: {generations}")
        self.write_log("-" * 60)
        
        # 2. Inisialisasi populasi
        populasi = inisialisasi_populasi(pop_size, chromosome_len)
        
        global_best_chrom = None
        global_best_fitness = -1
        
        # Chart points coordinates tracker
        history_fitness = []
        
        # We run the generations in a delayed loop using Tkinter `after` to allow smooth animations!
        def run_generation_step(gen):
            nonlocal populasi, global_best_chrom, global_best_fitness
            
            # Hitung fitness
            fitness_list = [hitung_fitness(ind) for ind in populasi]
            
            # Terbaik generasi ini
            best_gen_fitness = -1
            best_gen_chrom = None
            for i in range(pop_size):
                if fitness_list[i] > best_gen_fitness:
                    best_gen_fitness = fitness_list[i]
                    best_gen_chrom = populasi[i]
            
            # Terbaik global
            if best_gen_fitness > global_best_fitness:
                global_best_fitness = best_gen_fitness
                global_best_chrom = best_gen_chrom.copy()
            
            # Log
            self.write_log(f"[Gen {gen+1:02d}] Fitness Terbaik: {best_gen_fitness:3d} | Kromosom: {best_gen_chrom}")
            
            # Plot the new point to graph
            history_fitness.append(best_gen_fitness)
            self.plot_graph(history_fitness, generations)
            
            # Create next generation
            populasi_baru = []
            if global_best_chrom is not None:
                populasi_baru.append(global_best_chrom.copy()) # Elitisme
                
            while len(populasi_baru) < pop_size:
                parent1, parent2 = seleksi_pasangan(populasi, fitness_list, tournament_size=2)
                child1, child2 = crossover_uniform(parent1, parent2, pc)
                child1 = mutasi_swap(child1, pm)
                child2 = mutasi_swap(child2, pm)
                
                populasi_baru.append(child1)
                if len(populasi_baru) < pop_size:
                    populasi_baru.append(child2)
                    
            populasi = populasi_baru
            
            # Check if next generation exists
            if gen + 1 < generations:
                # Loop delay 100ms for premium fluid visual feedback
                self.root.after(120, lambda: run_generation_step(gen + 1))
            else:
                finish_optimization()
                
        def finish_optimization():
            self.write_log("-" * 60)
            self.write_log("✨ PROSES OPTIMASI SELESAI DENGAN SUKSES! ✨")
            
            # Show final data
            if global_best_chrom is not None:
                self.best_chrom_lbl.config(text=str(global_best_chrom))
                
                barang_dibeli = []
                total_ukuran = 0
                total_keuntungan = 0
                
                for i in range(len(global_best_chrom)):
                    if global_best_chrom[i] == 1:
                        barang_dibeli.append(f"Barang {i+1}")
                        total_ukuran += UKURAN[i]
                        total_keuntungan += KEUNTUNGAN[i]
                        
                self.selected_items_lbl.config(text=", ".join(barang_dibeli) if barang_dibeli else "Tidak Ada")
                self.total_profit_lbl.config(text=f"{total_keuntungan} Poin")
                self.total_size_lbl.config(text=f"{total_ukuran} / {max_capacity}")
                
                if total_ukuran <= max_capacity and total_keuntungan > 0:
                    self.status_lbl.config(text="SOLUSI VALID & OPTIMAL! ✅", bg='#14532d', fg='#4ade80')
                else:
                    self.status_lbl.config(text="BATAS TERLEBIHI ❌", bg='#881337', fg='#fda4af')
                    
            self.reset_btn_state()
            
        # Start the recursive animated loop
        run_generation_step(0)
        
    def reset_btn_state(self):
        self.is_running = False
        self.run_btn.config(bg=ACCENT_BLUE, fg="#040815", text="JALANKAN ALGORITMA GENETIKA (LIVE STREAM)")
        
    def plot_graph(self, history, total_gen):
        self.chart_canvas.delete("line")
        
        margin_left = 45
        margin_right = 15
        margin_bottom = 15
        margin_top = 10
        
        plot_w = self.canvas_width - margin_left - margin_right
        plot_h = self.canvas_height - margin_top - margin_bottom
        
        points = []
        for idx, val in enumerate(history):
            # Calculate coordinates
            # X coordinate
            if total_gen > 1:
                x = margin_left + (idx / (total_gen - 1)) * plot_w
            else:
                x = margin_left + plot_w
                
            # Y coordinate (scaled for max fitness 130)
            max_val = 130
            y = (self.canvas_height - margin_bottom) - (val / max_val) * plot_h
            points.append((x, y))
            
        # Draw glowing lines connecting points
        if len(points) > 1:
            for i in range(len(points) - 1):
                p1 = points[i]
                p2 = points[i+1]
                # Glow effect underlay line
                self.chart_canvas.create_line(p1[0], p1[1], p2[0], p2[1], fill="#0369a1", width=5, tags="line")
                # Sharp core line
                self.chart_canvas.create_line(p1[0], p1[1], p2[0], p2[1], fill=ACCENT_BLUE, width=2, tags="line")
                
            # Draw glowing dots on vertices
            for p in points:
                self.chart_canvas.create_oval(p[0]-3, p[1]-3, p[0]+3, p[1]+3, fill=ACCENT_GREEN, outline="#ffffff", width=1, tags="line")

if __name__ == "__main__":
    root = tk.Tk()
    app = GeneticAlgorithmGUI(root)
    root.mainloop()
