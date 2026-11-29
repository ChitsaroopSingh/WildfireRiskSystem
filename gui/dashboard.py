
import customtkinter as ctk
from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from gui.prediction_view import PredictionView
from gui.region_view import RegionView
from gui.resource_view import ResourceView
from gui.allocation_view import AllocationView
from matplotlib.patches import Patch

CHART_BG = "#2b2b2b"
CHART_TEXT = "#e6e6e6"
LEVEL_COLORS = {"High": "#e74c3c", "Medium": "#f39c12", "Low": "#2ecc71"}

class Dashboard:

    def __init__(self, regions, resources, allocator, predictor):

        self.regions = regions
        self.resources = resources
        self.allocator = allocator
        self.predictor = predictor

        ctk.set_appearance_mode("dark")
        ctk.set_default_color_theme("green")

        self.root = ctk.CTk()
        self.root.title("Wildfire Risk Management System")
        self.root.geometry("1150x750")

        self.create_layout()
        self.refresh_dashboard()

    def create_layout(self):

        # Main layout
        self.root.grid_columnconfigure(1, weight=1)
        self.root.grid_rowconfigure(0, weight=1)

        # Sidebar
        sidebar = ctk.CTkFrame(self.root, width=220, corner_radius=0)
        sidebar.grid(row=0, column=0, sticky="nsew")
        sidebar.grid_propagate(False)

        ctk.CTkLabel(
            sidebar,
            text="WILDFIRE\nMANAGEMENT",
            font=("Arial", 22, "bold")
        ).pack(pady=35)

        navigation = [
            ("Dashboard", self.refresh_dashboard),
                        ("Region Management",
             lambda: RegionView(self.root, self.regions,self.refresh_dashboard)),
            ("Resource Management",
             lambda: ResourceView(
                 self.root, self.resources, self.regions,
                 self.refresh_dashboard
             )),
            ("Resource Allocation",
             lambda: AllocationView(
                 self.root, self.regions,
                 self.resources, self.allocator,
                 self.refresh_dashboard
             )),
             ("Wildfire Risk Prediction",
            lambda: PredictionView(
                    self.root,
                    self.regions,
                    self.predictor,
                    self.refresh_dashboard
                ))
        ]

        for name, command in navigation:

            ctk.CTkButton(
                sidebar,
                text=name,
                height=42,
                command=command
            ).pack(fill="x", padx=15, pady=8)

        # Main content
        self.content = ctk.CTkScrollableFrame(self.root, fg_color="transparent")
        self.content.grid(
            row=0, column=1, sticky="nsew", padx=25, pady=20
        )

        self.content.grid_columnconfigure((0, 1), weight=1)

        ctk.CTkLabel(
            self.content,
            text="Wildfire Risk Dashboard",
            font=("Arial", 27, "bold")
        ).grid(row=0, column=0, sticky="w", pady=(5, 20))

        ctk.CTkButton(
            self.content,
            text="Refresh Dashboard",
            width=150,
            command=self.refresh_dashboard
        ).grid(row=0, column=1, sticky="e", pady=(5, 20))

        # Summary cards
        self.card_values = {}

        card_info = [
            ("Total Regions", "regions"),
            ("High-Risk Regions", "high_risk"),
            ("Total Resources", "resources"),
            ("Available Resources", "available")
        ]

        for i, (title, key) in enumerate(card_info):

            card = ctk.CTkFrame(self.content, height=110)
            card.grid(
                row=1,
                column=i % 2,
                sticky="ew",
                padx=8,
                pady=8
            )

            # Use a second row for the remaining cards
            if i >= 2:
                card.grid(row=2, column=i % 2)

            ctk.CTkLabel(
                card,
                text=title,
                font=("Arial", 14)
            ).pack(pady=(15, 5))

            value_label = ctk.CTkLabel(
                card,
                text="0",
                font=("Arial", 25, "bold")
            )
            value_label.pack(pady=5)

            self.card_values[key] = value_label

        # Chart section
        chart_frame = ctk.CTkFrame(self.content)
        chart_frame.grid(
            row=3,
            column=0,
            columnspan=2,
            sticky="nsew",
            padx=8,
            pady=15
        )

        ctk.CTkLabel(
            chart_frame,
            text="Regional Wildfire Risk Scores",
            font=("Arial", 18, "bold")
        ).pack(pady=10)

        self.figure = Figure(figsize=(7, 2.8), dpi=100, facecolor=CHART_BG)
        self.ax = self.figure.add_subplot(111)

        self.canvas = FigureCanvasTkAgg(
            self.figure,
            master=chart_frame
        )
        self.canvas.get_tk_widget().pack(
            fill="both", expand=True, padx=10, pady=10
        )
        # ML Prediction Results
        ctk.CTkLabel(
            self.content,
            text="ML Prediction Results (Burned Area)",
            font=("Arial", 18, "bold")
        ).grid(
            row=4,
            column=0,
            columnspan=2,
            sticky="w",
            padx=8,
            pady=10
        )

        self.prediction_display = ctk.CTkTextbox(
            self.content,
            height=130
        )

        self.prediction_display.grid(
            row=5,
            column=0,
            columnspan=2,
            sticky="ew",
            padx=8,
            pady=5
        )

    def refresh_dashboard(self):

        high_risk = sum(
            1 for region in self.regions
            if region.risk_level.lower() == "high"
        )

        available = sum(
            1 for resource in self.resources
            if resource.available
        )

        self.card_values["regions"].configure(
            text=str(len(self.regions))
        )

        self.card_values["high_risk"].configure(
            text=str(high_risk)
        )

        self.card_values["resources"].configure(
            text=str(len(self.resources))
        )

        self.card_values["available"].configure(
            text=str(available)
        )

        # Update chart
        self.ax.clear()
        self.ax.set_facecolor(CHART_BG)

        for side in ("top", "right"):
            self.ax.spines[side].set_visible(False)
        for side in ("left", "bottom"):
            self.ax.spines[side].set_color("#555555")
        self.ax.tick_params(colors=CHART_TEXT)

        if self.regions:
            names = [r.name for r in self.regions]
            base = [r.risk_score for r in self.regions]
            residual = [self.allocator.residual_risk(r) for r in self.regions]
            colors = [LEVEL_COLORS.get(r.risk_level, "#7f8c8d")
                      for r in self.regions]

            x = range(len(names))
            w = 0.38
            b1 = self.ax.bar([i - w / 2 for i in x], base, w, color=colors)
            b2 = self.ax.bar([i + w / 2 for i in x], residual, w,
                             color="#5dade2")

            for bars in (b1, b2):
                for bar in bars:
                    self.ax.text(
                        bar.get_x() + bar.get_width() / 2,
                        bar.get_height() + 1.5,
                        str(int(bar.get_height())),
                        ha="center", va="bottom",
                        color=CHART_TEXT, fontsize=9
                    )

            self.ax.axhline(40, ls="--", lw=0.8, color="#888888")
            self.ax.axhline(70, ls="--", lw=0.8, color="#888888")
            self.ax.set_xticks(list(x))
            self.ax.set_xticklabels(
                names, color=CHART_TEXT,
                rotation=15 if len(names) > 4 else 0
            )
            self.ax.set_ylim(0, 110)
            self.ax.set_ylabel("Risk score", color=CHART_TEXT)
            self.ax.yaxis.grid(True, color="#3a3a3a")
            self.ax.set_axisbelow(True)
            self.ax.legend(
                handles=[
                    Patch(color=LEVEL_COLORS["High"], label="High"),
                    Patch(color=LEVEL_COLORS["Medium"], label="Medium"),
                    Patch(color=LEVEL_COLORS["Low"], label="Low"),
                    Patch(color="#5dade2", label="After resources"),
                ],
                loc="lower center", bbox_to_anchor=(0.5, 1.0),
                ncol=4, frameon=False, labelcolor=CHART_TEXT, fontsize=9
            )
        else:
            self.ax.text(
                0.5, 0.5, "No regions available",
                ha="center", va="center", color=CHART_TEXT
            )

        self.figure.tight_layout()
        self.canvas.draw()

        # Display ML predictions
        self.prediction_display.configure(state="normal")
        self.prediction_display.delete("1.0", "end")

        predictions_found = False

        for region in self.regions:

            if region.predicted_burned_area is not None:

                predictions_found = True

                self.prediction_display.insert(
                    "end",
                    f"{region.name}: "
                    f"{region.predicted_burned_area:.2f} hectares\n"
                )

        if not predictions_found:

            self.prediction_display.insert(
                "end",
                "No ML predictions available yet. "
                "Use the Wildfire Risk Prediction page."
            )

        self.prediction_display.configure(state="disabled")
        
    def run(self):
        self.root.mainloop()
