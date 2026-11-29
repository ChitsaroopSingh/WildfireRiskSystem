
class FireResource:

    def __init__(self, resource_id, name):
        self.resource_id = resource_id
        self.name = name
        self.available = True
        self.assigned_region = None

    def assign_resource(self, region):
        if not self.available:
            print(self.name, "is already assigned.")
            return False

        self.assigned_region = region.name
        self.available = False

        print(self.name, "assigned to", region.name)
        return True

    def release_resource(self):
        self.assigned_region = None
        self.available = True

        print(self.name, "is now available.")

    def calculate_capacity(self):
        raise NotImplementedError(
            "Child classes must implement calculate_capacity()"
        )
    def calculate_mitigation(self):
        # Fraction of a region's risk this resource offsets (tunable assumption)
        return 0.10

    def get_resource_info(self):
        return {
            "ID": self.resource_id,
            "Name": self.name,
            "Available": self.available,
            "Assigned Region": self.assigned_region,
            "Capacity": self.calculate_capacity()
        }


#child class 1
class FireEngine(FireResource):

    def __init__(self, resource_id, name, water_capacity):
        super().__init__(resource_id, name)
        self.water_capacity = water_capacity

    def calculate_capacity(self):
        return str(self.water_capacity) + " litres of water"
    


#child class 2
class FirefightingTeam(FireResource):

    def __init__(self, resource_id, name, team_size):
        super().__init__(resource_id, name)
        self.team_size = team_size

    def calculate_capacity(self):
        return str(self.team_size) + " firefighters"
    def calculate_mitigation(self):
        return 0.08


#child class 3
class Helicopter(FireResource):

    def __init__(self, resource_id, name, water_dropping_capacity):
        super().__init__(resource_id, name)
        self.water_dropping_capacity = water_dropping_capacity

    def calculate_capacity(self):
        return str(self.water_dropping_capacity) + " litres per drop"

    def calculate_mitigation(self):
        return 0.15
