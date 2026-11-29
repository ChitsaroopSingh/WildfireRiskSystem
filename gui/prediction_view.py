import customtkinter as ctk
from tkinter import messagebox
from gui.utils import bring_to_front
from src.prediction import RiskPredictor


class PredictionView:

    def __init__(self, parent, regions, predictor, on_prediction=None):

        self.regions = regions
        self.predictor = predictor
        self.on_prediction = on_prediction
        self.window = ctk.CTkToplevel(parent)
        self.window.title("Wildfire Risk Prediction")
        self.window.geometry("750x750")
        bring_to_front(self.window, parent)
        


        ctk.CTkLabel(
            self.window,
            text="WILDFIRE BURNED AREA PREDICTION",
            font=("Arial", 22, "bold")
        ).pack(pady=15)

        # Select region
        self.region_menu = ctk.CTkOptionMenu(
            self.window,
            values=[r.name for r in regions] if regions else ["No regions"]
        )
        self.region_menu.pack(pady=10)

        # Model input fields
        self.entries = {}

        self.input_frame = ctk.CTkScrollableFrame(
            self.window,
            width=600,
            height=450
        )
        self.input_frame.pack(padx=20, pady=10, fill="both", expand=True)

        fields = [
            ("X", "X coordinate"),
            ("Y", "Y coordinate"),
            ("month", "Month (e.g. aug)"),
            ("day", "Day (e.g. fri)"),
            ("FFMC", "FFMC"),
            ("DMC", "DMC"),
            ("DC", "DC"),
            ("ISI", "ISI"),
            ("temp", "Temperature"),
            ("RH", "Relative Humidity"),
            ("wind", "Wind Speed"),
            ("rain", "Rainfall")
        ]

        for key, label in fields:

            ctk.CTkLabel(
                self.input_frame,
                text=label
            ).pack(pady=(8, 2))

            entry = ctk.CTkEntry(
                self.input_frame,
                placeholder_text=f"Enter {label}"
            )
            entry.pack(fill="x", padx=20)

            self.entries[key] = entry

        ctk.CTkButton(
            self.window,
            text="Predict Burned Area",
            height=40,
            command=self.predict
        ).pack(pady=15)

        self.result_label = ctk.CTkLabel(
            self.window,
            text="Prediction will appear here",
            font=("Arial", 18, "bold")
        )
        self.result_label.pack(pady=15)

    def predict(self):

        try:

            selected_region = self.region_menu.get()

            region = next(
                (r for r in self.regions
                 if r.name == selected_region),
                None
            )

            if region is None:
                raise ValueError("Select a valid region.")

            conditions = {}

            for key, entry in self.entries.items():

                value = entry.get().strip()

                if not value:
                    raise ValueError(f"Enter a value for {key}.")

                if key in ["month", "day"]:
                    conditions[key] = value.lower()
                else:
                    conditions[key] = float(value)

            burned_area = self.predictor.predict_burned_area(
                conditions
            )

            region.update_prediction(burned_area)
            if self.on_prediction:
                self.on_prediction()
            self.result_label.configure(
                text=f"Predicted Burned Area: {burned_area:.2f} hectares"
            )

            messagebox.showinfo(
                "Prediction Complete",
                f"Prediction saved for {region.name}."
            )

        except ValueError as error:

            messagebox.showerror("Invalid Input", str(error))