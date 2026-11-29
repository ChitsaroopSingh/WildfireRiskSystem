import customtkinter as ctk
from tkinter import messagebox
from gui.utils import bring_to_front

class RegionView:

    def __init__(self, parent, regions, on_change=None):

        self.regions = regions
        self.on_change = on_change
        self.window = ctk.CTkToplevel(parent)
        self.window.title("Region Management")
        self.window.geometry("850x650")
        bring_to_front(self.window, parent)

        title = ctk.CTkLabel(
            self.window,
            text="REGION MANAGEMENT",
            font=("Arial", 22, "bold")
        )
        title.pack(pady=15)

        # Region list
        self.region_display = ctk.CTkTextbox(
            self.window,
            width=750,
            height=200
        )
        self.region_display.pack(padx=20, pady=10)

        

        # Add region section
        add_frame = ctk.CTkFrame(self.window)
        add_frame.pack(fill="x", padx=20, pady=10)

        ctk.CTkLabel(
            add_frame,
            text="Add New Region",
            font=("Arial", 17, "bold")
        ).pack(pady=10)

        self.name_entry = ctk.CTkEntry(
            add_frame, placeholder_text="Region name"
        )
        self.name_entry.pack(pady=5)

        self.temp_entry = ctk.CTkEntry(
            add_frame, placeholder_text="Temperature (°C)"
        )
        self.temp_entry.pack(pady=5)

        self.humidity_entry = ctk.CTkEntry(
            add_frame, placeholder_text="Humidity (%)"
        )
        self.humidity_entry.pack(pady=5)

        self.wind_entry = ctk.CTkEntry(
            add_frame, placeholder_text="Wind speed"
        )
        self.wind_entry.pack(pady=5)

        self.rain_entry = ctk.CTkEntry(
            add_frame, placeholder_text="Rainfall"
        )
        self.rain_entry.pack(pady=5)

        ctk.CTkButton(
            add_frame,
            text="Add Region",
            command=self.add_region
        ).pack(pady=10)

        # Update region section
        update_frame = ctk.CTkFrame(self.window)
        update_frame.pack(fill="x", padx=20, pady=10)

        ctk.CTkLabel(
            update_frame,
            text="Update Environmental Conditions",
            font=("Arial", 17, "bold")
        ).pack(pady=10)

        self.region_menu = ctk.CTkOptionMenu(
            update_frame,
            values=["No regions"]
        )
        self.region_menu.pack(pady=5)

        self.new_temp = ctk.CTkEntry(
            update_frame, placeholder_text="New temperature"
        )
        self.new_temp.pack(pady=5)

        self.new_humidity = ctk.CTkEntry(
            update_frame, placeholder_text="New humidity"
        )
        self.new_humidity.pack(pady=5)

        self.new_wind = ctk.CTkEntry(
            update_frame, placeholder_text="New wind speed"
        )
        self.new_wind.pack(pady=5)

        self.new_rain = ctk.CTkEntry(
            update_frame, placeholder_text="New rainfall"
        )
        self.new_rain.pack(pady=5)

        ctk.CTkButton(
            update_frame,
            text="Update Region",
            command=self.update_region
        ).pack(pady=10)

        self.refresh_regions()
        self.notify() #1
        

    def refresh_regions(self):

        self.region_display.configure(state="normal")
        self.region_display.delete("1.0", "end")

        for region in self.regions:
            info = region.get_region_info()

            self.region_display.insert(
                "end",
                f"{info}\n\n"
            )

        self.region_menu.configure(
            values=names if names else ["No regions"]
        )

        if self.region_menu.get() not in names:
            self.region_menu.set(names[0] if names else "No regions")

        names = [region.name for region in self.regions]

        self.region_menu.configure(
            values=names if names else ["No regions"]
        )

    def add_region(self):

        try:
            name = self.name_entry.get().strip()

            if not name:
                raise ValueError("Enter a region name.")
            if any(r.name.lower() == name.lower() for r in self.regions):
                raise ValueError("A region with this name already exists.")

            temperature = float(self.temp_entry.get())
            humidity = float(self.humidity_entry.get())
            wind = float(self.wind_entry.get())
            rainfall = float(self.rain_entry.get())

            if not 0 <= humidity <= 100:
                raise ValueError("Humidity must be between 0 and 100.")

            if wind < 0 or rainfall < 0:
                raise ValueError("Wind and rainfall cannot be negative.")

            region_id = max(
                (region.region_id for region in self.regions),
                default=0
            ) + 1

            from src.region import Region

            new_region = Region(
                region_id,
                name,
                temperature,
                humidity,
                wind,
                rainfall
            )

            self.regions.append(new_region)

            self.refresh_regions()
            self.notify()

            messagebox.showinfo(
                "Success", "Region added successfully."
            )

        except ValueError as error:
            messagebox.showerror("Invalid Input", str(error))

    def update_region(self):

        try:
            selected_name = self.region_menu.get()

            region = next(
                (r for r in self.regions if r.name == selected_name),
                None
            )

            if region is None:
                raise ValueError("Select a valid region.")

            temperature = float(self.new_temp.get())
            humidity = float(self.new_humidity.get())
            wind = float(self.new_wind.get())
            rainfall = float(self.new_rain.get())

            region.update_environment(
                temperature,
                humidity,
                wind,
                rainfall
            )

            self.refresh_regions()
            self.notify()

            messagebox.showinfo(
                "Success", "Region updated successfully."
            )

        except ValueError as error:
            messagebox.showerror("Invalid Input", str(error))

    def notify(self):
        if self.on_change:
            self.on_change()