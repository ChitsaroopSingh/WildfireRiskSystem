from src.region import Region
from src.resource import FireEngine, FirefightingTeam, Helicopter
from src.allocator import ResourceAllocator
from gui.dashboard import Dashboard
from src.prediction import RiskPredictor

predictor = RiskPredictor()


# Regions
r1 = Region(1, "North Forest", 38, 25, 15, 2)
r2 = Region(2, "South Forest", 30, 65, 8, 10)
r3 = Region(3, "East Forest", 35, 35, 12, 1)

# r1.update_risk(90, "High")
# r2.update_risk(30, "Low")
# r3.update_risk(65, "Medium")

regions = [r1, r2, r3]


# Resources
resources = [
    FireEngine(101, "Engine 1", 5000),
    FireEngine(102, "Engine 2", 4000),
    FirefightingTeam(103, "Team Alpha", 8),
    Helicopter(104, "Helicopter 1", 800)
]


# Allocator
allocator = ResourceAllocator(resources)


# Launch GUI
app = Dashboard(regions, resources, allocator, predictor)
app.run()