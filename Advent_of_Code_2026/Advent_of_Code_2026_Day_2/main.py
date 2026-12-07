
input_file = "./Advent_of_Code_2026/Advent_of_Code_2026_Day_2/input.txt"

def read() -> str:
    with open(input_file, "r") as file:
        return file.readlines()[0]
    
waypoints = "roygbv"

def encode(str):
    return waypoints.index(str)

def decode(idx):
    return waypoints[idx]

def walk(cmds: str):
    walked = 0
    curr = 0
    
    for cmd in cmds:
        next = encode(cmd)
        walked += next - curr if next > curr else next + 6 - curr if next < curr else 6
        # print(decode(curr), decode(next), walked)
        curr = next
    
    return walked
       
def rearrange(cmds: str):
    return "".join(w * cmds.count(w) for w in reversed(waypoints[1:] + waypoints[:1]))
       
def main():
    cmds = read()
    p1 = walk(cmds)
    
    cmds = rearrange(cmds)
    
    p2 = walk(cmds)
    
    print(f"Part 1: {p1}")
    print(f"Part 2: {p2}")   
        
main()