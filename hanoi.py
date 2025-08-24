import sys

class Node():
    def __init__(self, state, parent, action):
        self.state = state
        self.parent = parent
        self.action = action

class StackFrontier():
    def __init__(self):
        self.frontier = []

    def add(self, node):
        self.frontier.append(node)

    def contains_state(self, state):
        return any(node.state == state for node in self.frontier)

    def empty(self):
        return len(self.frontier) == 0

    def remove(self):
        if self.empty():
            raise Exception("empty frontier")
        else:
            node = self.frontier[-1]
            self.frontier = self.frontier[:-1]
            return node

class QueueFrontier(StackFrontier):
    def remove(self):
        if self.empty():
            raise Exception("empty frontier")
        else:
            node = self.frontier[0]
            self.frontier = self.frontier[1:]
            return node

class Hanoi():

    def __init__(self, filename):
        with open(filename) as f:
            contents = f.read().splitlines()

        self.num_disks = 3
        self.start_tower = "A"
        self.goal_tower = "C"

        for line in contents:
            if line.startswith("disks="):
                self.num_disks = int(line.split("=")[1])
            elif line.startswith("start="):
                self.start_tower = line.split("=")[1].strip().upper()
            elif line.startswith("goal="):
                self.goal_tower = line.split("=")[1].strip().upper()

        # estado inicial
        full_stack = tuple(range(self.num_disks, 0, -1))  # (n, ..., 2, 1)
        empty = ()
        if self.start_tower == "A":
            self.start_state = (full_stack, empty, empty)
        elif self.start_tower == "B":
            self.start_state = (empty, full_stack, empty)
        elif self.start_tower == "C":
            self.start_state = (empty, empty, full_stack)
        else:
            raise Exception("Torre inicial inválida")

        # estado meta (usar elif para que el else aplique bien)
        if self.goal_tower == "A":
            self.goal_state = (full_stack, empty, empty)
        elif self.goal_tower == "B":
            self.goal_state = (empty, full_stack, empty)
        elif self.goal_tower == "C":
            self.goal_state = (empty, empty, full_stack)
        else:
            raise Exception("Torre meta inválida")

        self.solution = None
        self.num_explored = 0

    def print(self):
        print("\nEstado actual:")
        # Mostrar el estado inicial si no hay solución; o el meta si ya resolviste
        state = self.start_state if self.solution is None else self.goal_state
        print(f"A: {list(state[0])}")
        print(f"B: {list(state[1])}")
        print(f"C: {list(state[2])}")

        if self.solution:
            print("\nSecuencia de movimientos:")
            for step in self.solution[0]:
                print(step)

    def neighbors(self, state):
        """Genera todos los estados alcanzables con un movimiento legal."""
        result = []
        pegs = ["A", "B", "C"]

        for i, peg_from in enumerate(state):
            if not peg_from:  # torre vacía
                continue
            disk = peg_from[-1]  # disco superior
            for j, peg_to in enumerate(state):
                if i == j:
                    continue
                if not peg_to or peg_to[-1] > disk:
                    # construir nuevo estado moviendo 'disk' de i -> j
                    new_state = [list(peg) for peg in state]
                    new_state[i] = list(new_state[i][:-1])  # quita tope
                    new_state[j].append(disk)               # agrega en destino
                    new_state = tuple(tuple(peg) for peg in new_state)
                    action = f"{pegs[i]} → {pegs[j]} (disco {disk})"
                    result.append((action, new_state))
        return result

    def solve(self):
        """Resuelve el problema con BFS (mínimo número de movimientos)."""
        start = Node(state=self.start_state, parent=None, action=None)
        frontier = QueueFrontier()  # ¡instancia!
        frontier.add(start)
        self.explored = set()

        while True:
            if frontier.empty():
                raise Exception("No hay solución")

            node = frontier.remove()
            self.num_explored += 1

            if node.state == self.goal_state:
                actions = []
                states = []
                while node.parent is not None:
                    actions.append(node.action)
                    states.append(node.state)
                    node = node.parent
                actions.reverse()
                states.reverse()
                self.solution = (actions, states)
                return

            self.explored.add(node.state)

            for action, state in self.neighbors(node.state):
                if not frontier.contains_state(state) and state not in self.explored:
                    child = Node(state=state, parent=node, action=action)
                    frontier.add(child)

# ---- main ----
if len(sys.argv) != 2:
    sys.exit("Usage: python hanoi.py hanoi.txt")

h = Hanoi(sys.argv[1])
print("Resolviendo Torres de Hanoi...")
h.solve()
print("Estados explorados:", h.num_explored)
h.print()
