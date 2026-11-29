class ResourceAllocator:

    def __init__(self, resources):
        self.resources = resources

    MAX_MITIGATION = 0.6

    def residual_risk(self, region):
        mitigation = sum(
            res.calculate_mitigation()
            for res in self.resources
            if res.assigned_region == region.name
        )
        return round(
            region.risk_score * (1 - min(mitigation, self.MAX_MITIGATION))
        )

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

                # Resources already assigned (e.g. manually) count toward a region's share
        counts = {
            region.name: sum(
                1 for res in self.resources
                if res.assigned_region == region.name
            )
            for region in sorted_regions
        }

        # Each free resource goes to the region with the highest
        # risk per resource it already holds (proportional to risk)
        for resource in self.resources:

            if not resource.available:
                continue

            region = max(
                sorted_regions,
                key=lambda r: r.risk_score / (counts[r.name] + 1)
            )

            if resource.assign_resource(region):
                allocation[region.name].append(resource.name)
                counts[region.name] += 1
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