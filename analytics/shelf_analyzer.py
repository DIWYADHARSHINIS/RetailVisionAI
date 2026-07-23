from analytics.zones import *

def get_shelf(x, y):

    zones = {
        "Shelf A": SHELF_A,
        "Shelf B": SHELF_B,
        "Shelf C": SHELF_C,
        "Shelf D": SHELF_D
    }

    for name, (x1,y1,x2,y2) in zones.items():

        if x1 <= x <= x2 and y1 <= y <= y2:
            return name

    return "Walkway"