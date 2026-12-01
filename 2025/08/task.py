from dataclasses import dataclass, field
from math import sqrt


@dataclass
class JunctionBox:
    x: int
    y: int
    z: int
    connections: list[JunctionBox] = field(default_factory=list)
    circuit: Circuit | None = None

    def distance_to(self, other_box: JunctionBox):
        return sqrt(
            pow(self.x - other_box.x, 2) + 
            pow(self.y - other_box.y, 2) + 
            pow(self.z - other_box.z, 2)
        )
    
    def __str__(self):
        return f"{self.x},{self.y},{self.z}"

class Circuit:
    boxes: list[JunctionBox]
    merged = False

    def __init__(self, initial: JunctionBox):
        self.boxes = [initial]
        initial.circuit = self
    
    def merge_from(self, other_circuit: Circuit):
        if self == other_circuit:
            return
        self.boxes.extend(other_circuit.boxes)
        for box in other_circuit.boxes:
            box.circuit = self
        other_circuit.boxes = []
        other_circuit.merged = True

def build_junction_boxes(lines: list[str]) -> list[JunctionBox]:
    boxes: list[JunctionBox] = []
    for line in lines:
        coords = line.split(",")
        boxes.append(JunctionBox(int(coords[0]), int(coords[1]), int(coords[2])))
    return boxes

def compute_distances(boxes: list[JunctionBox]) -> list[tuple[float, JunctionBox, JunctionBox]]:
    distances: list[tuple[float, JunctionBox, JunctionBox]] = []
    for l_id, left_box in enumerate(boxes):
        for right_box in boxes[l_id+1:]:
            if left_box == right_box:
                continue

            distances.append((left_box.distance_to(right_box), left_box, right_box))
    
    distances.sort(key=lambda x: x[0])
    return distances

def task1(input_lines: list[str]):
    boxes = build_junction_boxes(input_lines)
    circuits = [Circuit(box) for box in boxes]

    distances = compute_distances(boxes)

    iterations = 1000
    for i in range(iterations):        
        _, left_box, right_box = distances[i]

        # debugging
        # circuit_sizes = [str(len(x.boxes)) for x in circuits if not x.merged]
        # circuit_count = str(len([x for x in circuits if not x.merged]))
        # debug_string = "Circuits (" + circuit_count + "): " + ", ".join(circuit_sizes)
        # print(f"Merging {left_box} and {right_box} - {debug_string}")

        left_box.connections.append(right_box)
        right_box.connections.append(left_box)
        if left_box.circuit is not None and right_box.circuit is not None:
            left_box.circuit.merge_from(right_box.circuit)
    
    circuits = [x for x in circuits if not x.merged]
    print(len(circuits))
    circuits.sort(key=lambda x: len(x.boxes), reverse=True)

    one = len(circuits[0].boxes)
    two = len(circuits[1].boxes)
    three = len(circuits[2].boxes)

    print(one)
    print(two)
    print(three)

    print(one * two * three)

def task2(input_lines: list[str]):
    boxes = build_junction_boxes(input_lines)
    circuits = [Circuit(box) for box in boxes]

    distances = compute_distances(boxes)

    last_connection: tuple[float, JunctionBox, JunctionBox] | None = None
    while len(circuits) > 1:
        last_connection = distances.pop(0)  
        _, left_box, right_box = last_connection

        # debugging
        # circuit_sizes = [str(len(x.boxes)) for x in circuits if not x.merged]
        # circuit_count = str(len([x for x in circuits if not x.merged]))
        # debug_string = "Circuits (" + circuit_count + "): " + ", ".join(circuit_sizes)
        # print(f"Merging {left_box} and {right_box} - {debug_string}")

        left_box.connections.append(right_box)
        right_box.connections.append(left_box)
        if left_box.circuit is not None and right_box.circuit is not None:
            left_box.circuit.merge_from(right_box.circuit)
        circuits = [x for x in circuits if not x.merged]
    
    print(len(circuits))

    if last_connection is None:
        print("No last connection found :(")
        return
    print(last_connection[1])
    print(last_connection[2])

    print(last_connection[1].x * last_connection[2].x)