# goit-algo-hw-06

## Preparation

Create and activate a virtual environment:

```bash
python -m venv venv
```

and install dependencies:

```bash
pip install -r requirements.txt
```

## Overview

The graph used in the tasks is defined in `my_graph.py`.
It contains the graph object `MY_GRAPH`, nodes as `STREETS`, and connections as `CONNECTIONS`.


## Task 1: Network modeling and analysis

### Run

```bash
python task1.py
```

### Output

```
Number of nodes: 9
Number of edges: 12

Is the graph oriented: False
Is the graph weighted: True
Is the graph connected: True

Graph density percent (how connected the graph is): 33.33%

Degree of each node (how many connections each node has):
  'Bagrationi St. - Tbel Abuseridze St. Intersection': 2
  'Agmashenebeli St. Bottom': 3
  'Gen A. Abashidze St. Bottom': 3
  'Gudiashvili St. Bottom': 3
  'Juli Shartava Ave. Bottom': 2
  'Agmashenebeli St. Top': 3
  'Gen A. Abashidze St. Top': 3
  'Gudiashvili St. Top': 3
  'Juli Shartava Ave. Top': 2

Average degree: 2.67
```

### Media

![Graph Visualization](./media/Figure_1.png)

## Task 2: DFS and BFS comparisons

### Run

```bash
python task2.py
```

### Output

```
=== DEPTH-FIRST SEARCH (DFS) ORDER ===

- Bagrationi St. - Tbel Abuseridze St. Intersection
- Agmashenebeli St. Bottom
- Gen A. Abashidze St. Bottom
- Gudiashvili St. Bottom
- Juli Shartava Ave. Bottom
- Juli Shartava Ave. Top
- Gudiashvili St. Top
- Gen A. Abashidze St. Top
- Agmashenebeli St. Top

=== BREADTH-FIRST SEARCH (BFS) ORDER ===

- Bagrationi St. - Tbel Abuseridze St. Intersection
- Agmashenebeli St. Top
- Agmashenebeli St. Bottom
- Gen A. Abashidze St. Top
- Gen A. Abashidze St. Bottom
- Gudiashvili St. Top
- Gudiashvili St. Bottom
- Juli Shartava Ave. Top
- Juli Shartava Ave. Bottom
```

### Висновки

#### **Пошук у глибину (DFS)**

Проходить граф, йдучи якомога глибше вздовж кожної гілки перед поверненням назад.

Дивлячись на output програми: DFS проходить тільки один шлях без повернення назад, пояснення: спочатку алгоритм проходить нижню вулицю до кінця, та оскільки всі точки зв'язані - ми не повертаємось назад, та переходимо на верхню вулицю та робимо коло до точки звідки ми стартували.

Якщо поекспериментувати та прибрати зв'язок між Juli Shartavava Ave. Top та Bottom, то DFS повернеться назад до перехрестя та пройде верхню вулицю вже від початку.


#### **Пошук у ширину (BFS)**

Проходить граф рівень за рівнем, відвідуючи всіх сусідів на поточній відстані перед переходом далі.

Дивлячись на output програми: BFS шаг за шагом чергує між двома паралельними вулицями, відвідуючи одну точку на одній вулиці, потім відповідну точку на іншій вулиці, і так далі.

#### **Відмінність:**

DFS віддає перевагу одному маршруту і досліджує його повністю, тоді як BFS перевіряє всі близькі альтернативи на кожному рівні. BFS краще підходить для знаходження найкоротшого шляху між двома точками. DFS підходить для детального дослідження всіх можливих шляхів.

## Task 3: Dijkstra's Algorithm Implementation

### Run

```bash
python task3.py
```

### Output

```
Найкоротші відстані від 'Bagrationi St. - Tbel Abuseridze St. Intersection':
  Bagrationi St. - Tbel Abuseridze St. Intersection: 0.00
  Agmashenebeli St. Bottom: 1.00
  Gen A. Abashidze St. Bottom: 2.20
  Gudiashvili St. Bottom: 3.40
  Juli Shartava Ave. Bottom: 4.60
  Agmashenebeli St. Top: 1.50
  Gen A. Abashidze St. Top: 2.70
  Gudiashvili St. Top: 3.90
  Juli Shartava Ave. Top: 5.10
```
