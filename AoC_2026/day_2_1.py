def read_input():
    with open("D:/Programming/repos/AoC/AoC_2026/day_2_1_input.txt", "r") as f:
        data = f.readlines()
        letters = []
        for letter in data[0]:
            letters.append(letter)
    return letters

def generate_waypoints(text):
    waypoints = ["roygbv"]
    for move in range(len(text)):
        waypoints[0] += "roygbv"
    return waypoints

def trace_waypoints(path, waypoints):
    count = 0
    for move in path:
        steps = 0
        for point in waypoints[0]:
            if move == point and steps != 0:
                waypoints[0] = waypoints[0][steps:]
                break
            elif move == point and steps == 0:
                steps += 6
                waypoints[0] = waypoints[0][steps:]
                break
            else:
                steps += 1
        count += steps

        #count += len(move)
    return count

def check_result(count):
    if count == 35:
        return True
    return False

waypoints = generate_waypoints(read_input())
print(trace_waypoints(read_input(), waypoints))
#print(check_result(trace_waypoints(read_input(), waypoints)))
#print(check_result(trace_waypoints(generate_waypoints(read_input()))))