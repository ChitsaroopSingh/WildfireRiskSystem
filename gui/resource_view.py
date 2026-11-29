import customtkinter as ctk
from tkinter import messagebox
from gui.utils import bring_to_front
from src.resource import FireEngine, FirefightingTeam, Helicopter


class ResourceView:

    def __init__(self, parent, resources, regions, on_change=None):
        self.on_change = on_change
        self.resources = resources
        self.regions = regions

        self.window = ctk.CTkToplevel(parent)
        self.window.title("Resource Management")
        self.window.geometry("850x700")
        container = ctk.CTkScrollableFrame(self.window)
        container.pack(fill="both", expand=True)
        bring_to_front(self.window, parent)

        title = ctk.CTkLabel(
            container,
            text="FIREFIGHTING RESOURCE MANAGEMENT",
            font=("Arial", 22, "bold")
        )
        title.pack(pady=15)

        # Resource display
        self.resource_display = ctk.CTkTextbox(
            container,
            width=750,
            height=220
        )
        self.resource_display.pack(padx=20, pady=10)

        # Add resource section
        add_frame = ctk.CTkFrame(container)
        add_frame.pack(fill="x", padx=20, pady=10)

        ctk.CTkLabel(
            add_frame,
            text="Add New Resource",
            font=("Arial", 17, "bold")
        ).pack(pady=10)

        self.type_menu = ctk.CTkOptionMenu(
            add_frame,
            values=["Fire Engine", "Firefighting Team", "Helicopter"]
        )
        self.type_menu.pack(pady=5)

        self.name_entry = ctk.CTkEntry(
            add_frame,
            placeholder_text="Resource name"
        )
        self.name_entry.pack(pady=5)

        self.capacity_entry = ctk.CTkEntry(
            add_frame,
            placeholder_text="Capacity (litres / people)"
        )
        self.capacity_entry.pack(pady=5)

        ctk.CTkButton(
            add_frame,
            text="Add Resource",
            command=self.add_resource
        ).pack(pady=10)

        # Assignment section
        action_frame = ctk.CTkFrame(container)
        action_frame.pack(fill="x", padx=20, pady=10)

        ctk.CTkLabel(
            action_frame,
            text="Assign or Release Resource",
            font=("Arial", 17, "bold")
        ).pack(pady=10)

        self.resource_menu = ctk.CTkOptionMenu(
            action_frame,
            values=["No resources"]
        )
        self.resource_menu.pack(pady=5)

        self.region_menu = ctk.CTkOptionMenu(
            action_frame,
            values=["No regions"]
        )
        self.region_menu.pack(pady=5)

        button_row = ctk.CTkFrame(action_frame, fg_color="transparent")
        button_row.pack(pady=10)

        ctk.CTkButton(
            button_row, text="Assign to Region", width=140,
            command=self.assign_resource
        ).pack(side="left", padx=5)

        ctk.CTkButton(
            button_row, text="Release Resource", width=140,
            command=self.release_resource
        ).pack(side="left", padx=5)

        ctk.CTkButton(
            button_row, text="Release All", width=140,
            fg_color="#c0392b", hover_color="#962d22",
            command=self.release_all_resources
        ).pack(side="left", padx=5)

        self.refresh_resources()

    def refresh_resources(self):

        self.resource_display.configure(state="normal")
        self.resource_display.delete("1.0", "end")

        for resource in self.resources:

            info = resource.get_resource_info()

            self.resource_display.insert(
                "end",
                f"{info}\n\n"
            )

        self.resource_display.configure(state="disabled")

        resource_names = [
            resource.name for resource in self.resources
        ]

        region_names = [
            region.name for region in self.regions
        ]

        self.resource_menu.configure(
            values=resource_names if resource_names else ["No resources"]
        )

        self.region_menu.configure(
            values=region_names if region_names else ["No regions"]
        )
        if self.resource_menu.get() not in resource_names:
            self.resource_menu.set(
                resource_names[0] if resource_names else "No resources"
            )

        if self.region_menu.get() not in region_names:
            self.region_menu.set(
                region_names[0] if region_names else "No regions"
            )

    def add_resource(self):

        try:
            name = self.name_entry.get().strip()

            if not name:
                raise ValueError("Enter a resource name.")
            if any(r.name.lower() == name.lower() for r in self.resources):
                raise ValueError("A resource with this name already exists.")

            capacity = int(self.capacity_entry.get())

            if capacity <= 0:
                raise ValueError("Capacity must be greater than zero.")

            resource_id = max(
                (r.resource_id for r in self.resources),
                default=100
            ) + 1

            resource_type = self.type_menu.get()

            if resource_type == "Fire Engine":
                resource = FireEngine(
                    resource_id, name, capacity
                )

            elif resource_type == "Firefighting Team":
                resource = FirefightingTeam(
                    resource_id, name, capacity
                )

            else:
                resource = Helicopter(
                    resource_id, name, capacity
                )

            self.resources.append(resource)

            self.refresh_resources()
            self.notify()
            messagebox.showinfo(
                "Success", "Resource added successfully."
            )

            self.name_entry.delete(0, "end")
            self.capacity_entry.delete(0, "end")

        except ValueError as error:
            messagebox.showerror("Invalid Input", str(error))

    def assign_resource(self):

        resource_name = self.resource_menu.get()
        region_name = self.region_menu.get()

        resource = next(
            (r for r in self.resources if r.name == resource_name),
            None
        )

        region = next(
            (r for r in self.regions if r.name == region_name),
            None
        )

        if resource is None or region is None:
            messagebox.showerror(
                "Error", "Select a valid resource and region."
            )
            return

        if resource.assign_resource(region):
            messagebox.showinfo(
                "Success", "Resource assigned successfully."
            )
        else:
            messagebox.showwarning(
                "Unavailable", "This resource is already assigned."
            )

        self.refresh_resources()
        self.notify()
    def release_resource(self):

        resource_name = self.resource_menu.get()

        resource = next(
            (r for r in self.resources if r.name == resource_name),
            None
        )

        if resource is None:
            messagebox.showerror(
                "Error", "Select a valid resource."
            )
            return

        if resource.available:
            messagebox.showwarning(
                "Unavailable", "This resource is already available."
            )
            return

        resource.release_resource()

        self.refresh_resources()
        self.notify()
        messagebox.showinfo(
            "Success", "Resource released successfully."
        )
    def release_all_resources(self):

        assigned = [r for r in self.resources if not r.available]

        if not assigned:
            messagebox.showinfo(
                "Nothing to release",
                "All resources are already available."
            )
            return

        if not messagebox.askyesno(
            "Release all",
            f"Release all {len(assigned)} assigned resources?"
        ):
            return

        for resource in assigned:
            resource.release_resource()

        self.refresh_resources()
        self.notify()
    def notify(self):
        if self.on_change:
            self.on_change()