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
    group.add(Student('Моргунова Александра Денисовна', '2008-04-01', 'БИВТ-25-1', 4.8))
    print("Студент успешно добавлен")
    students = group.list()
    for student in students:
        print(student)
```
![Картинка 1](img/lab9/add.png)
### Для find() 
```python
    found = group.find('Моргунова Александра Денисовна')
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