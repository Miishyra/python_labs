class Node:
    def __init__(self, value):
        self.value = value
        self.next = None
    
    def __str__(self):
        return f"[{self.value}]"

class SinglyLinkedList:
    def __init__(self):
        self.head = None
        self.tail = None
        self._size = 0
    
    def append(self, value):
        new_node = Node(value)
        if not self.head:
            self.head = new_node
        else:
            self.tail.next = new_node
        self.tail = new_node
        self._size += 1
    
    def prepend(self, value):
        new_node = Node(value)
        new_node.next = self.head
        self.head = new_node
        if not self.tail:
            self.tail = new_node
        self._size += 1
    
    def get(self, idx):
        if idx < 0 or idx >= self._size:
            raise IndexError("Индекс вне диапазона")
        current = self.head
        for _ in range(idx):
            current = current.next
        return current.value
    
    def remove(self, value):
        if not self.head:
            return False
        
        if self.head.value == value:
            self.head = self.head.next
            if not self.head:
                self.tail = None
            self._size -= 1
            return True
        
        current = self.head
        while current.next and current.next.value != value:
            current = current.next
        
        if not current.next:
            return False
        
        if current.next == self.tail:
            self.tail = current
        current.next = current.next.next
        self._size -= 1
        return True
    
    def __iter__(self):
        current = self.head
        while current:
            yield current.value
            current = current.next
    
    def __len__(self):
        return self._size
    
    def __str__(self):
        result = []
        current = self.head
        while current:
            result.append(str(current))
            if current.next:
                result.append("->")
            current = current.next
        result.append("-> None")
        return " ".join(result)

if __name__ == "__main__":
    print("=== Тестирование Связного Списка ===")
    lst = SinglyLinkedList()
    
    print("Добавляем в конец: 1, 2, 3")
    lst.append(1)
    lst.append(2)
    lst.append(3)
    print(f"Список: {lst}")
    
    print("\nДобавляем в начало: 0")
    lst.prepend(0)
    print(f"Список: {lst}")
    
    print(f"\nЭлемент с индексом 2: {lst.get(2)}")
    
    print("\nУдаляем значение 2")
    if lst.remove(2):
        print(f"Список после удаления: {lst}")
    
    print(f"\nРазмер списка: {len(lst)}")
    print(f"Все элементы: {list(lst)}")