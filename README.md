## Лабораторная работа 9
### A. Реализовать класс Student (models.py)
```python
import sys
import os

# Добавляем путь к проекту
sys.path.insert(0, r'C:\Users\denis\python_labs')

from src.lab8.models import Student
import csv
from pathlib import Path
from typing import List


sys.path.append(r"C:\Users\denis\python_labs\src")
class Group():
    def __init__(self, storage_path: str):
        self.path = Path(storage_path)
        if not self.path.exists():
            # СОЗДАЕМ ПАПКУ ПЕРЕД СОЗДАНИЕМ ФАЙЛА
            self.path.parent.mkdir(parents=True, exist_ok=True)
            self.path.write_text("fio,birthdate,group,gpa\n", encoding='utf-8')
        
        # Проверяем заголовок только если файл не пустой
        content = self.path.read_text(encoding='utf-8').strip()
        if content and not content.split('\n')[0] == 'fio,birthdate,group,gpa':
            raise ValueError('Не корректный заголовок')

    def _ensure_storage_exists(self): # Метод для обеспечения существования файла хранилища
        if not self.path.exists():
            self.path.parent.mkdir(parents=True, exist_ok=True)
            with open(self.path, 'w', encoding='utf-8') as f:
                f.write('fio,birthdate,group,gpa\n')

    def _read_all(self) -> List[dict]: # Метод для чтения всех данных из файла
        self._ensure_storage_exists()
        with open(self.path, 'r', encoding='utf-8') as f:
            return list(csv.DictReader(f))

    def list(self): # Метод для получения списка всех студентов в виде списка строк
        with open(self.path, 'r', encoding='utf-8') as f:
            rd = csv.reader(f)
            next(rd)
            students = list(rd)
        return students
    
    def _write_all(self, students: List[dict]): # Метод для записи всех данных в файл
        with open(self.path, 'w', encoding='utf-8', newline='') as f:
            writer = csv.DictWriter(f, fieldnames=['fio', 'birthdate', 'group', 'gpa'])
            writer.writeheader()
            writer.writerows(students)

    def add(self, student: Student): # Метод для добавления нового студента
        rows = self._read_all()
        if any(row['fio'] == student.fio for row in rows):
            raise ValueError(f"Студент {student.fio} уже существует")
        rows.append({
            'fio': student.fio,
            'birthdate': student.birthdate,
            'group': student.group,
            'gpa': str(student.gpa)  # Преобразуем в строку для CSV
        })
        self._write_all(rows)
    

    def find(self, substr: str): # Метод для поиска студентов по подстроке в ФИО
        with open(self.path, 'r', encoding='utf-8') as f:
            rd = list(csv.DictReader(f))
        # Преобразуем GPA в число при создании объектов Student
        return [Student(r['fio'], r['birthdate'], r['group'], float(r['gpa'])) for r in rd if substr in r['fio']]
    
    def remove(self, fio: str): # Метод для удаления студента по ФИО
        with open(self.path, 'r', encoding='utf-8') as f:
            rd = csv.DictReader(f)
            data_new = [r for r in rd if fio not in r['fio']]
        
        # Исправляем проблему с заголовками
        fieldnames = ['fio', 'birthdate', 'group', 'gpa']
        with open(self.path, 'w', newline='', encoding='utf-8') as f:
            wr = csv.DictWriter(f, fieldnames=fieldnames)
            wr.writeheader()
            if data_new:  # Если список не пустой
                wr.writerows(data_new)

    def update(self, fio: str, **fields): # Метод для обновления данных студента
        # Создаем временного студента с преобразованием типов
        for key, value in fields.items():
            if key == 'gpa':
                fields[key] = float(value)  # Преобразуем GPA в число
        
        # Создаем временного студента
        temp_student = Student(fio, **fields)
        data = {
            'fio': fio,
            'birthdate': temp_student.birthdate if 'birthdate' in fields else '',
            'group': temp_student.group if 'group' in fields else '',
            'gpa': str(temp_student.gpa) if 'gpa' in fields else ''
        }
        
        with open(self.path, 'r', encoding='utf-8') as f:
            rd = list(csv.DictReader(f))
            found = False
            for r in rd:
                if fio in r['fio']:
                    # Обновляем только указанные поля
                    if 'birthdate' in fields:
                        r['birthdate'] = data['birthdate']
                    if 'group' in fields:
                        r['group'] = data['group']
                    if 'gpa' in fields:
                        r['gpa'] = data['gpa']
                    found = True
                    break 
        
        if not found:
            raise ValueError(f"Студент {fio} не найден")
        
        fieldnames = ['fio', 'birthdate', 'group', 'gpa']
        with open(self.path, 'w', newline='', encoding='utf-8') as f:
            wr = csv.DictWriter(f, fieldnames=fieldnames)
            wr.writeheader()
            wr.writerows(rd)


if __name__ == "__main__":
    group = Group(r'C:\Users\denis\python_labs\src\data\students.csv')
    group.add(Student('Моргунова Александра', '2008-04-01', 'БИВТ-25-1', 4.8))
    print("Студент успешно добавлен")
    students = group.list()
    for student in students:
        print(student)
```
![Картинка 1](img/lab9/nc.png)
### Для list() 
```python
print(group.list())
```
![Картинка 1](img/lab9/list.png)
### Для add() 
```python
    group.add(Student('Моргунова Александра', '2008-04-01', 'БИВТ-25-1', 4.8))
    print("Студент успешно добавлен")
    students = group.list()
    for student in students:
        print(student)
```
![Картинка 1](img/lab9/add.png)
### Для find() 
```python
    found = group.find('Моргунова Александрa')
    print("Найденные студенты:")
    for student in found:
        print(f"{student.fio}, {student.birthdate}, {student.group}, {student.gpa}")
```
![Картинка 1](img/lab9/find.png)
### Для remove() 
```python
    group.remove('Моргунова Александра')
    for student in group.list():
        print(student)
```
![Картинка 1](img/lab9/remove.png)
### Для update() 
```python
    group.update('Петрова Маргарита Сергеевна', **{'birthdate': '2007-06-24', 'group': 'БИВТ-25-4', 'gpa': 4.2})
    for student in group.list():
        print(student)
```
![Картинка 1](img/lab9/update.png)


## Лабораторная работа 10
### A. Реализовать Stack и Queue (src/lab10/structures.py)
```python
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
    print("Тестирование Стека")
    s = Stack()
    s.push(1)
    s.push(2)
    s.push(3)
    print(f"Добавили 1, 2, 3: {s}")
    print(f"Извлекли: {s.pop()}")
    print(f"Верхний элемент: {s.peek()}")
    print(f"Размер: {len(s)}")
    print(f"Пустой? {s.is_empty()}")
    
    print("Тестирование Очереди")
    q = Queue()
    q.enqueue(1)
    q.enqueue(2)
    q.enqueue(3)
    print(f"Добавили 1, 2, 3: {q}")
    print(f"Извлекли: {q.dequeue()}")
    print(f"Первый элемент: {q.peek()}")
    print(f"Размер: {len(q)}")
    print(f"Пустая? {q.is_empty()}")
```
![Картинка 1](img/lab10/1.png)

### B. Реализовать SinglyLinkedList (src/lab10/linked_list.py)
```python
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
    print("Тестирование Связного Списка")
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
```
![Картинка 1](img/lab10/2.png)
## Реализованные структуры:

### 1. Стек (LIFO)
- **Операции:** push, pop, peek
- **Сложность:** O(1) для всех операций
- **Использование:** отмена действий, вызов функций

### 2. Очередь (FIFO)
- **Операции:** enqueue, dequeue, peek
- **Сложность:** O(1) для всех операций
- **Использование:** обработка задач, BFS

### 3. Связный список
- **Операции:** append, prepend, remove, get
- **Сложность:** 
  - Добавление: O(1)
  - Поиск/удаление: O(n)
- **Использование:** когда неизвестен размер данных

---