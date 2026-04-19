#6822771885_HW4
import numpy as np

def get_point(string):
    """
    Takes a string as input and returns a valid point (x,y,z)
    if the input contains exactly three numeric values. Otherwise, it returns None.
    """
    parts = string.split()
    if len(parts) == 3:
        try:
            x = float(parts[0])
            y = float(parts[1])
            z = float(parts[2])
            return (x, y, z)
        except ValueError:
            return None
    return None

def distance(p1, p2):
    """Computes and returns the Euclidean distance between two points."""
    return np.linalg.norm(np.array(p1) - np.array(p2))

def compute_path(points):
    """
    Calculates the distances between consecutive points in a list
    and returns the total distance.
    """
    total_distance = 0.0
    for i in range(len(points) - 1):
        dist = distance(points[i], points[i+1])
        print(f"P{i+1}->P{i+2}={dist:.2f}")
        total_distance += dist
    return total_distance

def P():
    points = []
    point_num = 1
    
    while True:
        user_input = input(f"P{point_num}: ")
        
        if user_input.strip().lower() == "end":
            break
        
        pt = get_point(user_input)
        if pt is not None:
            points.append(pt)
            point_num += 1
            
    print()
    
    if len(points) < 2:
        print("There are fewer than two points.")
        print("There is no distance output.")
    else:
        print(f"There are {len(points)} points in total.")
        total = compute_path(points)
        print(f"Total distance is {total:.2f} units.")

if __name__ == "__main__":
    P()
