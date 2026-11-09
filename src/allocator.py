class ResourceAllocator:

    def __init__(self, resources):
        self.resources = resources

    def allocate(self, regions):

        # Sort regions from highest to lowest risk
        sorted_regions = sorted(
            regions,
            key=lambda region: region.risk_score,
            reverse=True
        )

        # Create an empty allocation list for every region
        allocation = {
            region.name: [] for region in sorted_regions
        }

        if not sorted_regions:
            return allocation

        # Distribute resources across regions in priority order
        for i, resource in enumerate(self.resources):

            if resource.available:
                region = sorted_regions[i % len(sorted_regions)]

                if resource.assign_resource(region):
                    allocation[region.name].append(resource.name)

        return allocation

    def display_allocation(self, allocation):

        print("\n===== RESOURCE ALLOCATION REPORT =====")

        for region, resources in allocation.items():

            print("\nRegion:", region)

            if resources:
                for resource in resources:
                    print(" -", resource)
            else:
                print(" - No resources assigned")