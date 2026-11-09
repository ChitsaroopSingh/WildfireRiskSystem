class SimulationManager:

    def __init__(self, regions, resources, allocator):

        self.regions = regions
        self.resources = resources
        self.allocator = allocator

    def display_regions(self):

        print("\n===== FOREST REGIONS =====")

        for region in self.regions:
            print(region.get_region_info())

    def display_resources(self):

        print("\n===== AVAILABLE RESOURCES =====")

        for resource in self.resources:
            print(resource.get_resource_info())

    def run_allocation(self):

        print("\nStarting resource allocation...")

        allocation = self.allocator.allocate(self.regions)

        self.allocator.display_allocation(allocation)

        return allocation

    def run_simulation(self):

        print("\n========== WILDFIRE SIMULATION ==========")

        self.display_regions()

        self.display_resources()

        self.run_allocation()

        print("\n========== SIMULATION COMPLETE ==========")