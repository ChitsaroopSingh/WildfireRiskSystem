import customtkinter as ctk
from tkinter import messagebox
from gui.utils import bring_to_front

class AllocationView:

    def __init__(self, parent, regions, resources, allocator, on_change=None):

        self.regions = regions
        self.resources = resources
        self.allocator = allocator
        self.on_change = on_change
        self.window = ctk.CTkToplevel(parent)
        self.window.title("Resource Allocation")
        self.window.geometry("850x650")
        bring_to_front(self.window, parent)
        title = ctk.CTkLabel(
            self.window,
            text="RESOURCE ALLOCATION",
            font=("Arial", 22, "bold")
        )
        title.pack(pady=20)

        description = ctk.CTkLabel(
            self.window,
            text="Allocate firefighting resources based on regional risk priority",
            font=("Arial", 13)
        )
        description.pack(pady=5)

        # Display regional risk information
        self.region_display = ctk.CTkTextbox(
            self.window,
            width=750,
            height=180
        )
        self.region_display.pack(padx=20, pady=15)

        self.show_regions()

        # Allocation button
        ctk.CTkButton(
            self.window,
            text="Run Resource Allocation",
            width=250,
            height=45,
            command=self.run_allocation
        ).pack(pady=15)

        # Allocation results
        ctk.CTkLabel(
            self.window,
            text="Allocation Report",
            font=("Arial", 18, "bold")
        ).pack(pady=5)

        self.result_display = ctk.CTkTextbox(
            self.window,
            width=750,
            height=220
        )
        self.result_display.pack(padx=20, pady=10)

    def show_regions(self):

        self.region_display.insert(
            "end", "REGIONAL RISK PRIORITY\n\n"
        )

        sorted_regions = sorted(
            self.regions,
            key=lambda region: region.risk_score,
            reverse=True
        )

        for region in sorted_regions:

            self.region_display.insert(
                "end",
                f"{region.name} | "
                f"Risk: {region.risk_score}/100 | "
                f"Level: {region.risk_level}\n"
            )

        self.region_display.configure(state="disabled")

    def run_allocation(self):

        if not any(r.available for r in self.resources):
            messagebox.showwarning(
                "No resources",
                "All resources are already assigned. "
                "Release some in Resource Management first."
            )
            return

        # Run the existing allocator
        allocation = self.allocator.allocate(self.regions)

        self.result_display.configure(state="normal")
        self.result_display.delete("1.0", "end")

        self.result_display.insert(
            "end", "===== ALLOCATION RESULTS =====\n\n"
        )

        for region, assigned_resources in allocation.items():

            self.result_display.insert(
                "end", f"Region: {region}\n"
            )

            if assigned_resources:

                for resource in assigned_resources:
                    self.result_display.insert(
                        "end", f"  - {resource}\n"
                    )

            else:
                self.result_display.insert(
                    "end", "  - No resources assigned\n"
                )

            self.result_display.insert("end", "\n")

        self.result_display.configure(state="disabled")
        if self.on_change:
            self.on_change()