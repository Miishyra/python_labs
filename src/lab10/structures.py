from collections import deque

class Stack:
    def __init__(self):
        self._data = []
    
    def push(self, item):
        self._data.append(item)
    
    def pop(self):
        if self.is_empty():
            raise IndexError("Стек пуст")
        return self._data.pop()
    
    def peek(self):
        return None if self.is_empty() else self._data[-1]
    
    def is_empty(self):
        return len(self._data) == 0
    
    def __len__(self):
        return len(self._data)
    
    def __str__(self):
        return f"Стек: {self._data}"

class Queue:
    def __init__(self):
        self._data = deque()
    
    def enqueue(self, item):
        self._data.append(item)
    
    def dequeue(self):
        if self.is_empty():
            raise IndexError("Очередь пуста")
        return self._data.popleft()
    
    def peek(self):
        return None if self.is_empty() else self._data[0]
    
    def is_empty(self):
        return len(self._data) == 0
    
    def __len__(self):
        return len(self._data)
    
    def __str__(self):
        return f"Очередь: {list(self._data)}"

if __name__ == "__main__":
    print("=== Тестирование Стека ===")
    s = Stack()
    s.push(1)
    s.push(2)
    s.push(3)
    print(f"Добавили 1, 2, 3: {s}")
    print(f"Извлекли: {s.pop()}")
    print(f"Верхний элемент: {s.peek()}")
    print(f"Размер: {len(s)}")
    print(f"Пустой? {s.is_empty()}")
    
    print("\n=== Тестирование Очереди ===")
    q = Queue()
    q.enqueue(1)
    q.enqueue(2)
    q.enqueue(3)
    print(f"Добавили 1, 2, 3: {q}")
    print(f"Извлекли: {q.dequeue()}")
    print(f"Первый элемент: {q.peek()}")
    print(f"Размер: {len(q)}")
    print(f"Пустая? {q.is_empty()}")