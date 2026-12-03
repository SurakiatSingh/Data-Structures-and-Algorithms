# ====================================================
# Campus Map Manager - ระบบแผนที่มหาวิทยาลัย
# ====================================================

# ---------- ส่วนที่ 1: โครงสร้างข้อมูล BST ----------
class Node:
    def __init__(self, key, info):
        self.key = key
        self.info = info
        self.left = None
        self.right = None

class BST:
    def __init__(self):
        self.root = None

    def insert(self, key, info):
        if self.root is None:
            self.root = Node(key, info)
        else:
            self._insert(self.root, key, info)

    def _insert(self, node, key, info):
        if key < node.key:
            if node.left is None:
                node.left = Node(key, info)
            else:
                self._insert(node.left, key, info)
        elif key > node.key:
            if node.right is None:
                node.right = Node(key, info)
            else:
                self._insert(node.right, key, info)

    def search(self, key):
        return self._search(self.root, key)

    def _search(self, node, key):
        if node is None:
            return None
        if node.key == key:
            return node.info
        elif key < node.key:
            return self._search(node.left, key)
        else:
            return self._search(node.right, key)

    def inorder(self):
        self._inorder(self.root)

    def _inorder(self, node):
        if node:
            self._inorder(node.left)
            print(f"{node.key} : {node.info}")
            self._inorder(node.right)

# ---------- ส่วนที่ 2: โครงสร้างข้อมูลกราฟ ----------
campus_map = {
    'หอพัก': ['โรงอาหาร', 'ตึกA'],
    'โรงอาหาร': ['หอพัก', 'ตึกB'],
    'ตึกA': ['หอพัก', 'สนามกีฬา'],
    'ตึกB': ['โรงอาหาร', 'สนามกีฬา'],
    'สนามกีฬา': ['ตึกA', 'ตึกB']
}

# ---------- ส่วนที่ 3: อัลกอริทึม BFS ----------
def bfs_path(graph, start, goal):
    visited = []
    queue = [[start]]

    while queue:
        path = queue.pop(0)
        node = path[-1]

        if node == goal:
            return path

        if node not in visited:
            for neighbor in graph[node]:
                new_path = list(path)
                new_path.append(neighbor)
                queue.append(new_path)
            visited.append(node)
    return None
# ---------- ส่วนที่ 3.1: วาดแผนที่ด้วย turtle ----------
import turtle

# กำหนดตำแหน่ง (x, y) ของแต่ละสถานที่บนแผนที่
positions = {
    'หอพัก': (-200, 0),
    'โรงอาหาร': (-50, -100),
    'ตึกA': (50, 50),
    'ตึกB': (200, -50),
    'สนามกีฬา': (100, 150)
}

def draw_map(graph, positions, title="แผนที่มหาวิทยาลัย"):
    screen = turtle.Screen()
    screen.title(title)
    screen.bgcolor("white")

    pen = turtle.Turtle()
    pen.hideturtle()
    pen.speed(0)

    # ตรวจตำแหน่งก่อนวาด
    for node in graph:
        if node not in positions:
            print("ยังไม่ได้กำหนดตำแหน่งของ:", node)
            return

    # วาดเส้นเชื่อม (สีเทา)
    pen.color("gray")
    drawn = set()
    for u in graph:
        for v in graph[u]:
            edge = tuple(sorted([u, v]))
            if edge not in drawn:
                pen.up()
                pen.goto(positions[u])
                pen.down()
                pen.goto(positions[v])
                drawn.add(edge)

    # วาดจุด (node) และชื่อ
    pen.color("blue")
    for node in positions:
        x, y = positions[node]
        pen.up()
        pen.goto(x, y)
        pen.dot(5)
        pen.write(node, align="center", font=("Arial", 10, "normal"))

    turtle.done()


# ---------- ส่วนที่ 4: เพิ่มข้อมูลสถานที่ใน BST ----------
bst = BST()
bst.insert("หอพัก", "เปิด 24 ชม. - สำหรับนักศึกษาในมหาวิทยาลัย")
bst.insert("โรงอาหาร", "เปิด 07:00 - 20:00")
bst.insert("ตึกA", "เปิด 08:00 - 18:00")
bst.insert("ตึกB", "เปิด 08:00 - 18:00")
bst.insert("สนามกีฬา", "เปิด 06:00 - 22:00")

# ---------- ส่วนที่ 5: เมนูหลักของโปรแกรม ----------
def show_menu():
    print("\n===== CAMPUS MAP MANAGER =====")
    print("1. แสดงรายชื่อสถานที่ทั้งหมด")
    print("2. ค้นหาข้อมูลสถานที่")
    print("3. หาทางระหว่างสถานที่ (BFS)")
    print("4. แสดงเส้นทางพร้อมข้อมูลสถานที่")
    print("5. แสดงแผนที่")
    print("6. ออกจากโปรแกรม")

# ---------- ส่วนที่ 6: ฟังก์ชันหลัก ----------
def main():
    while True:
        show_menu()
        choice = input("เลือกเมนู (1-6): ")

        if choice == '1':
            print("\nรายชื่อสถานที่ทั้งหมด:")
            bst.inorder()

        elif choice == '2':
            name = input("กรอกชื่อสถานที่: ")
            info = bst.search(name)
            if info:
                print(f"\n{name} : {info}")
            else:
                print("ไม่พบข้อมูลสถานที่นี้")

        elif choice == '3':
            start = input("เริ่มจากสถานที่: ")
            goal = input("ปลายทาง: ")
            if start not in campus_map or goal not in campus_map:
                print("❌ ไม่มีสถานที่นี้ในแผนที่")
                continue

            path = bfs_path(campus_map, start, goal)
            if path:
                print("\nเส้นทางที่สั้นที่สุด:")
                print(" → ".join(path))
            else:
                print("❌ ไม่พบเส้นทาง")

        elif choice == '4':
            start = input("เริ่มจากสถานที่: ")
            goal = input("ปลายทาง: ")
            if start not in campus_map or goal not in campus_map:
                print("❌ ไม่มีสถานที่นี้ในแผนที่")
                continue

            path = bfs_path(campus_map, start, goal)
            if path:
                print("\nเส้นทางที่สั้นที่สุด:")
                print(" → ".join(path))
                print("\nข้อมูลสถานที่ระหว่างทาง:")
                for place in path:
                    info = bst.search(place)
                    if info:
                        print(f"- {place}: {info}")
                    else:
                        print(f"- {place}: (ไม่มีข้อมูล)")
            else:
                print("❌ ไม่พบเส้นทาง")

        elif choice == '5':
            draw_map(campus_map, positions)


        elif choice == '6':
            print("ออกจากโปรแกรมเรียบร้อย ✅")
            break
        else:
            print("กรุณาเลือกเมนูที่ถูกต้อง (1-6)")

# ---------- เรียกใช้โปรแกรม ----------
if __name__ == "__main__":
    main()