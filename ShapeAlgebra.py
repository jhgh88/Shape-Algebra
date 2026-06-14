import turtle as T
import random

color_counter = 0
colors = ["#fa7e19", "#2d70b3", "#c74440", "#388c46", "#6042a6"]

T.hideturtle()
Sc = T.Screen()

def main():

    print("What would you like to do?")
    print("1. Create new polygon")
    print("2. Draw saved polygon")
    print("3. Retrieve polygon data")
    print("4. Perform polygon operations")
    print("5. Clear screen")
    print("6. Exit program")

    action = input("Enter 1-6 : ")
    print()

    if action == "1":
        create_polygon()
    elif action == "2":
        draw_saved_polygon()
    elif action == "3":
        retrieve_poly_data()
    elif action == "4":
        poly_operations()
    elif action == "5":
        clear_screen()
    elif action == "6":
        exit_program()
    else:
        print("Please enter only 1-6. Try again.\n")
        Sc.ontimer(main, 200)

def create_polygon():
    T.pu()
    print("How would you like to create a polygon?")
    print("1. Enter coordinates of points")
    print("2. Set coordinates using mouse clicks")
    print("3. Load coordinates from file")

    method = input("Enter 1-3. Any other key to cancel : ")

    if method == "1":  # Enter coordinates manually
        manual_input()
    elif method == "2":  # Set coordinates using mouse clicks
        mouse_input()
    elif method == "3":  # Load coordinates from file
        file_input()
    else:
        print("Polygon creation cancelled\n")
        Sc.ontimer(main, 200)

def draw_saved_polygon():
    global points, polys
    if len(polys) == 0:
        print("No saved polygons.\n")
        Sc.ontimer(main, 200)
        return

    print("Saved polygons:")
    for poly in polys:
        print(f"{poly} : {polys[poly]}")

    poly = input("Enter name of polygon to draw: ")
    if poly in polys:
        points = polys[poly]
        draw_polygon(name=poly)
    else:
        print("Polygon not found. Cancelling draw polygon.\n")
        T.ontimer(main, 200)

def retrieve_poly_data():
    global polys

    if len(polys) == 0:
        print("No polygon data.\n")
        Sc.ontimer(main, 200)
        return

    for poly in polys:
        print(f"{poly} : {polys[poly]}")

    rename_poly()
    delete_poly()
    export_to_file()

    Sc.ontimer(main, 200)
    print()

def poly_operations():
    global points, polys

    if len(polys) < 2:
        print("Not enough saved polygons. Minimum 2 polygons required to perform polygon operations.\n")
        Sc.ontimer(main, 200)
        return

    print("Which operation would you like to carry out?")
    print("1. Union of polygons")
    print("2. Intersection of polygons")
    print("3. Subtract polygons")
    op = input("Enter 1-3. Any other key to cancel : ")

    if op not in "123":
        print("Polygon operation cancelled.\n")
        Sc.ontimer(main, 200)
        return

    print()
    for poly in polys:
        print(f"{poly} : {polys[poly]}")

    if op == "1":
        print("Union of polygons: (polygon1)∪(polygon2)")
    elif op == "2":
        print("Intersection of polygons: (polygon1)∩(polygon2)")
    elif op == "3":
        print("Subtract polygons: (polygon1)-(polygon2)")

    poly1, poly2 = get_two_polys()
    segments1, segments2 = split_polys(poly1, poly2)  # Split poly1 and poly2 into segments
    segments_final = []
    for s1 in segments1:
        midpoint = ((s1[0][0] + s1[1][0]) / 2, (s1[0][1] + s1[1][1]) / 2)
        if op == "1" or op == "3":
            if not in_poly(midpoint, poly2):
                segments_final.append(s1)
        else:
            if in_poly(midpoint, poly2):
                segments_final.append(s1)

    for s2 in segments2:
        midpoint = ((s2[0][0] + s2[1][0]) / 2, (s2[0][1] + s2[1][1]) / 2)
        if op == "1":
            if not in_poly(midpoint, poly1):
                segments_final.append(s2)
        else:
            if in_poly(midpoint, poly1):
                segments_final.append(s2)

    points_final = segments_to_points(segments_final)
    if points_final: # If segments were successfully converted to points
        points = points_final
        draw_polygon(fill=True)
    else:
        print("Sorry. The program is unable to handle this case. Polygon operation cancelled.\n")
        Sc.ontimer(main, 200)

def clear_screen():
    key = input("Press C again to clear the screen. Any other key to cancel: ")
    if key == "C":
        T.clear()
        print("\nScreen cleared.")
    else:
        print("Clear screen cancelled.")
    print()
    T.ontimer(main, 200)

def next_color(): # Changes the color of turtle
    global color_counter

    color_counter += 1
    if color_counter >= len(colors):
        color_counter = 0
    T.color(colors[color_counter])

def exit_program():
    key = input("Press Q again to quit graphics. Any other key to continue. ")
    if key == "Q":
        T.bye()
        print("\nExiting program.")

def get_point(i, j): # Draw the given point
    T.color("black")
    T.speed(8)
    T.width(1)
    T.goto(i, j)
    if (i, j) in points:
        print(f"Repeated points are not allowed!")
    else:
        points.append((i, j))
        T.pd()
        T.dot(5)

def draw_polygon(x=None, y=None, name=None, call_main=True, fill=False):
    global polys, points
    if len(points) < 3:
        print("Minimum 3 points required to form polygon!")
        return

    Sc.onclick(None, 1)
    Sc.onclick(None, 3)

    next_color()
    T.speed(3)
    T.width(2)
    T.pu()
    if fill:
        T.begin_fill()
    for p in points:
        T.goto(p)
        T.pd()
    T.goto(points[0])
    if fill:
        T.end_fill()
    T.pu()

    if name is None:
        while True:
            name = input("Enter name of polygon: ")
            if name == "0":
                print('Cannot name a polygon as "0"! Try again.')
            elif name not in polys:
                break
            else:
                print(f'Polygon named "{name}" already exists!')
    polys[name] = points.copy()
    points = []

    print("Polygon drawn and saved\n")

    if call_main:
        Sc.ontimer(main, 200)

def manual_input():
    print("Enter coordinates in this format: x, y. Enter 0 to complete.")
    while True:
        point = input("Enter coordinate: ")

        if point == "0":
            if len(points) < 3:
                print("Minimum 3 points required to form a polygon!")
            else:
                draw_polygon()
                break
        else:
            try:
                point = coord_string_to_tuple(point)
                if point:
                    get_point(point[0], point[1])
                else:
                    print("Invalid format! Try again.")
            except ValueError:
                print("Invalid format! Try again.")

def mouse_input():
    print("Left-click to add points, right-click to finish.")
    Sc.onclick(get_point, 1)
    Sc.onclick(draw_polygon, 3)

def file_input():
    global points

    input_file = input("Enter input filename (e.g. file.txt) : ")
    try:
        with open(input_file, "r") as infile:
            poly_data = infile.readlines()
    except FileNotFoundError:
        print("File not found. Polygon creation cancelled.\n")
        Sc.ontimer(main, 200)
    else:
        for i in range(len(poly_data)):
            poly = poly_data[i]
            poly = poly.split(":")
            name = poly[0].strip()
            points = poly[1].strip().strip("[]").split("),")

            for j in range(len(points)):
                points[j] = points[j].strip("() ")
                points[j] = coord_string_to_tuple(points[j])

            print()
            if name in polys:  # If polygon name from file clashes with a saved polygon name
                print(f'Polygon "{name}" from file has the same name as the saved polygon "{name}".')
                name = input(f'Enter new name for polygon "{name}" from file: ')
                while name in polys:
                    name = input(f'Polygon named "{name}" already exists! Try again: ')

            if i == len(poly_data) - 1:  # If the polygon is the last polygon in the file, then call main()
                draw_polygon(name=name, call_main=True)
            else:
                draw_polygon(name=name, call_main=False)

def coord_string_to_tuple(p_string): # Converts coordinate input from user from string to tuple

    p_string = p_string.split(",")
    if len(p_string) != 2:
        return None
    
    x = float(p_string[0])
    y = float(p_string[1])

    return (x, y)

def rename_poly():
    rename = input("Would you like to rename any polygon? (Y/N) : ")

    while rename not in "YN":
        rename = input("Please enter Y or N: ")

    if rename == "Y":
        poly_old = input("Enter polygon to be renamed: ")
        if poly_old in polys:
            poly_new = input("Enter new name: ")
            if poly_new not in polys:
                polys[poly_new] = polys.pop(poly_old)
                print(f'"{poly_old}" renamed to "{poly_new}".\n')
                for poly in polys:
                    print(f"{poly} : {polys[poly]}")
            else:
                print(f'Polygon named "{poly_new}" already exists! Cancelling rename polygon.')
        else:
            print("Polygon not found. Cancelling rename polygon.")
    print()

def delete_poly():
    delete = input("Would you like to delete any polygon? (Y/N) : ")

    while delete not in "YN":
        delete = input("Please enter Y or N: ")

    if delete == "Y":
        poly_delete = input("Enter polygon to be deleted: ")
        if poly_delete in polys:
            polys.pop(poly_delete)
            print(f'"{poly_delete}" deleted.\n')
            for poly in polys:
                print(f"{poly} : {polys[poly]}")
        else:
            print("Polygon not found. Cancelling delete polygon.")
    print()

def export_to_file():
    global polys

    export = input("Would you like to export to file? (Y/N) : ")
    while export not in "YN":
        export = input("Please enter Y or N: ")

    if export == "Y":
        exports = {}
        print("Which polygons would you like to export? Input polygon names one by one. Enter 0 to finish.")
        while True:
            poly_export = input("Enter polygon: ")
            if poly_export in polys:
                if poly_export not in exports:
                    exports[poly_export] = polys[poly_export]
                else:
                    print(f'Polygon "{poly_export}" already selected.')
            elif poly_export == "0":
                break
            else:
                print("Polygon not found.")

        if len(exports) == 0:
            print("No polygons selected. Cancelling export to file.")
            return

        output_file = input("Enter output filename: ")
        with open(output_file, "w") as outfile:
            for poly in exports:
                print(f"{poly} : {exports[poly]}", file=outfile)
            print("Polygon data exported")

def get_two_polys(): # Get 2 saved polygons from user
    while True:
        poly1 = input("Enter name of polygon1: ")
        if poly1 in polys:
            break
        print("Polygon not found. Try again.")

    while True:
        poly2 = input("Enter name of polygon2: ")
        if poly2 in polys:
            if poly2 != poly1:
                break
            print("polygon2 cannot be the same as polygon1!. Try again.")
        print("Polygon not found. Try again.")

    return polys[poly1], polys[poly2]

def line_intersection(line1, line2): # Find intersection between 2 line segments

    x1 = line1[0][0]
    y1 = line1[0][1]
    x2 = line1[1][0]
    y2 = line1[1][1]

    x3 = line2[0][0]
    y3 = line2[0][1]
    x4 = line2[1][0]
    y4 = line2[1][1]

    try:
        t1 = ((y3 - y1)*(x4 - x3) - (x3 - x1)*(y4 - y3)) / ((x4 - x3)*(y2 - y1) - (x2 - x1)*(y4 - y3))
        t2 = ((y3 - y1)*(x2 - x1) - (x3 - x1)*(y2 - y1)) / ((x4 - x3)*(y2 - y1) - (x2 - x1)*(y4 - y3))
    except ZeroDivisionError:
        return None
    else:
        if 0 <= t1 <= 1 and 0 <= t2 <= 1:
            x_int = x1 + t1 * (x2 - x1)
            y_int = y1 + t1 * (y2 - y1)
            return (x_int, y_int)
        return None

def split_line(split_points, start, end): # Splits a line into segments at the intersection points
    
    if not split_points: # If there are no split points
        return [[start, end]]

    t_values = []
    # Calculate t values for each intersection point
    for intersection in split_points:
        try:
            t = (intersection[0] - start[0]) / (end[0] - start[0])
        except ZeroDivisionError:
            t = (intersection[1] - start[1]) / (end[1] - start[1])
        t_values.append(t)

    # Sort intersection points based on t value, which is distance from start point
    # Bubble sort
    for i in range(len(t_values) - 1):
        swapped = False
        for j in range(len(t_values) - 1 - i):
            if t_values[j] > t_values[j+1]:
                t_values[j], t_values[j+1] = t_values[j+1], t_values[j]
                split_points[j], split_points[j + 1] = split_points[j + 1], split_points[j]
                swapped = True
        if not swapped:
            break

    all_points = [start] + split_points + [end]
    segments = [[all_points[i], all_points[i+1]] for i in range(len(all_points) - 1)]

    return segments

def split_polys(poly1, poly2): # Convert list of points of polygon into a list of split segments

    edges1 = [[poly1[i - 1], poly1[i]] for i in range(len(poly1))]
    edges2 = [[poly2[i - 1], poly2[i]] for i in range(len(poly2))]

    edges1_split = []
    edges2_split = []

    # Split edges for poly1
    for e1 in edges1:
        intersections = []
        for e2 in edges2:
            intersection = line_intersection(e1, e2)
            if intersection:
                intersections.append(intersection)
        e1 = split_line(intersections, e1[0], e1[1])
        edges1_split.extend(e1)

    # Split edges for poly2
    for e2 in edges2:
        intersections = []
        for e1 in edges1:
            intersection = line_intersection(e1, e2)
            if intersection:
                intersections.append(intersection)
        e2 = split_line(intersections, e2[0], e2[1])
        edges2_split.extend(e2)

    return edges1_split, edges2_split

def in_poly(point, poly): # Checks whether the point is inside the given polygon.

    edges = [[poly[i - 1], poly[i]] for i in range(len(poly))]

    while True: # Repeat if ray to infinity crosses any vertex of the polygon
        intersection_count = 0
        rand_x = random.randint(2000, 3000)
        rand_y = random.randint(2000, 3000)
        for e in edges:
            intersection = line_intersection([point, (rand_x, rand_y)], e)
            if intersection: # If ray to infinity intersects with segment
                if intersection in poly: # If intersection is at vertex
                    break
                intersection_count += 1
        else: # If ray to infinity didn't cross any vertex of polygon
            break

    if intersection_count % 2 != 0:
        return True
    else:
        return False

def segments_to_points(segments): # Convert a list of segments of a polygon into a list of points of the polygon
    
    try:
        poly = [segments[0][0]]
    except IndexError: # For the special cases, the list of segments may be empty
        return None

    while len(segments) > 0:
        matched = False
        for e in segments:
            if poly[-1] == e[0]:
                poly.append(e[1])
                segments.remove(e)
                matched = True
            elif poly[-1] == e[1]:
                poly.append(e[0])
                segments.remove(e)
                matched = True
        if not matched:
            return None

    poly.pop() # Remove repeated point
    return poly

polys = {}
points = []

print("Welcome to Shape Algebra!")
main()
Sc.mainloop()