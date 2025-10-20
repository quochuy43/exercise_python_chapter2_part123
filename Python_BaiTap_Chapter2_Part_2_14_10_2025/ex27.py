sides = int(input("Enter number of sides (3-10): "))
shapes = {3: "triangle", 4: "quadrilateral", 5: "pentagon", 
          6: "hexagon", 7: "heptagon", 8: "octagon", 
          9: "nonagon", 10: "decagon"}
print(shapes.get(sides, "Error: number of sides must be between 3 and 10"))
