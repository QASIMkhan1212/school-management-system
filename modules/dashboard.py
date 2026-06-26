import customtkinter as ctk
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from database.db import get_dashboard_stats, get_monthly_attendance_chart_data, get_class_wise_student_count
from datetime import date
from utils.theme import COLORS, FONTS, LAYOUT

class DashboardFrame(ctk.CTkFrame):
    def __init__(self, parent):
        super().__init__(parent, fg_color=COLORS["bg_primary"])
        self.grid_columnconfigure((0, 1, 2, 3), weight=1)
        self.grid_rowconfigure((0, 1), weight=1)
        
        self.stats = get_dashboard_stats()
        self.setup_ui()

    def setup_ui(self):
        # Stats Cards
        self.create_stat_card("Students", str(self.stats['total_students']), "Active Students", 0)
        self.create_stat_card("Teachers", str(self.stats['total_teachers']), "Active Teachers", 1)
        self.create_stat_card("Staff", str(self.stats['total_staff']), "Active Staff", 2)
        self.create_stat_card("Attendance", f"{self.stats['today_student_attendance']['percentage']:.1f}%", "Today's Avg", 3)
        
        # Charts Area
        self.setup_charts()

    def create_stat_card(self, title, value, sub, col):
        card = ctk.CTkFrame(self, fg_color=COLORS["bg_card"], corner_radius=LAYOUT["corner_radius"])
        card.grid(row=0, column=col, padx=LAYOUT["widget_gap"], pady=LAYOUT["section_gap"], sticky="nsew")
        
        ctk.CTkLabel(card, text=title, font=FONTS["body_md"], text_color=COLORS["text_secondary"]).pack(pady=(15, 0))
        ctk.CTkLabel(card, text=value, font=FONTS["heading_xl"], text_color=COLORS["accent_blue"]).pack(pady=5)
        ctk.CTkLabel(card, text=sub, font=FONTS["body_sm"], text_color=COLORS["text_muted"]).pack(pady=(0, 15))

    def setup_charts(self):
        # Configure Matplotlib style
        plt.style.use('dark_background')
        
        # Attendance Chart
        self.fig, self.ax = plt.subplots(figsize=(6, 4), facecolor=COLORS["bg_primary"])
        self.ax.set_facecolor(COLORS["bg_primary"])
        
        attendance_data = get_monthly_attendance_chart_data(date.today().year)
        self.ax.plot(attendance_data['months'], attendance_data['percentages'], color=COLORS["accent_blue"], marker='o', linewidth=2)
        
        self.ax.set_title("Monthly Attendance %", color=COLORS["text_primary"], fontsize=12, pad=15)
        self.ax.grid(color=COLORS["bg_card"], linestyle='--', alpha=0.5)
        self.fig.tight_layout() # Prevent overlapping
        
        canvas = FigureCanvasTkAgg(self.fig, self)
        canvas.draw()
        canvas.get_tk_widget().grid(row=1, column=0, columnspan=2, padx=LAYOUT["card_padding"], pady=LAYOUT["card_padding"], sticky="nsew")
        
        # Class Distribution
        self.fig2, self.ax2 = plt.subplots(figsize=(6, 4), facecolor=COLORS["bg_primary"])
        self.ax2.set_facecolor(COLORS["bg_primary"])
        
        class_data = get_class_wise_student_count()
        classes = [c['class_name'] for c in class_data]
        counts = [c['count'] for c in class_data]
        
        self.ax2.bar(classes, counts, color=COLORS["accent_green"], width=0.6)
        
        self.ax2.set_title("Student Distribution per Class", color=COLORS["text_primary"], fontsize=12, pad=15)
        self.ax2.grid(axis='y', color=COLORS["bg_card"], linestyle='--', alpha=0.5)
        self.fig2.tight_layout() # Prevent overlapping
        
        canvas2 = FigureCanvasTkAgg(self.fig2, self)
        canvas2.draw()
        canvas2.get_tk_widget().grid(row=1, column=2, columnspan=2, padx=LAYOUT["card_padding"], pady=LAYOUT["card_padding"], sticky="nsew")

