---
title: "Collections"
subject: "Advanced Java"
subject_code: "CS-351-MJ-T"
unit: 1
semester: VI
type: unit-note
tags:
  - advanced-java
  - collections
  - generics
  - java
  - semester-vi
aliases:
  - "AJ Unit 1"
  - "Java Collections"
created: 2026-06-16
updated: 2026-06-16
hours: 4
content_status: in-progress
study_status: not-started
---

[[00-Dashboard/Home|Home]] | [[02-Semester-VI/Semester-VI-Dashboard|Semester VI]] | [[Overview]] | [[Syllabus]] | [[Unit-1]] | [[Unit-2]] | [[Unit-3]] | [[Unit-4]] | [[Unit-5]] | [[Important-Questions|Imp. Qs]] | [[Revision]] | [[Interview-Prep]]


# Chapter 1 — Collections

> [!note] Unit Overview
> The Java Collections Framework provides a unified architecture for storing and manipulating groups of objects. This unit covers all major collection types, iterators, ordering mechanisms, and generics.

Why do we need several collection types? A timetable needs to preserve course order, a set of enrolled IDs must reject duplicates, and a grade lookup needs a key-to-value mapping. Choosing the representation controls which operations are cheap and which invariants the program can rely on. The **official 4-hour scope** is 1.1 (List, Set, Map) and 1.2 (Comparator, Iterator, ListIterator, Enumeration). Queue, generics and other examples below are supplementary.

## Official syllabus checklist

- [ ] 1.1.1 List: ArrayList, LinkedList
- [ ] 1.1.2 Set: HashSet, TreeSet
- [ ] 1.1.3 Map: HashMap, Hashtable, TreeMap
- [ ] 1.2.1 Comparator, Iterator, ListIterator
- [ ] 1.2.2 Enumeration

## Learning Objectives

- [ ] Distinguish between List, Set, Map, and Queue interfaces
- [ ] Choose the appropriate collection class for a given use case
- [ ] Use `Comparable` and `Comparator` for custom sorting
- [ ] Write generic classes, methods, and bounded type parameters
- [ ] Use `Iterator` and `ListIterator` to traverse collections

---

## 1.1 Introduction to the Collection framework

The ==Java Collections Framework (JCF)== is a set of classes and interfaces in `java.util` package that provides ready-made data structures.

```mermaid
graph LR
  Iterable --> Collection
  Collection --> List
  Collection --> Set
  Collection --> Queue
  List --> ArrayList
  List --> LinkedList
  List --> Vector
  Set --> HashSet
  Set --> TreeSet
  Set --> LinkedHashSet
  Queue --> PriorityQueue
  Queue --> Deque
  Deque --> ArrayDeque
  Deque --> LinkedList
  Map --> HashMap
  Map --> TreeMap
  Map --> LinkedHashMap
  Map --> Hashtable
```

> [!tip] Key Point
> `Map` does **NOT** extend `Collection` interface. It is a separate hierarchy.

---

### 1.1.1 List — ArrayList and LinkedList

The List interface preserves encounter order and permits duplicates, so index 0 still means the first item. ArrayList stores references in a resizable array; LinkedList stores nodes connected in both directions. Inserting into the middle of an ArrayList shifts later elements. A LinkedList can relink a *known node* cheaply, but finding the node at index 500 still requires traversal. For most indexed reading, ArrayList is the simpler default.

### ArrayList

- Backed by a **dynamic array**
- Fast random access: O(1)
- Slow insertions/deletions in the middle: O(n)
- **Not thread-safe**

```java
import java.util.*;

public class ArrayListDemo {
    public static void main(String[] args) {
        List<String> list = new ArrayList<>();
        list.add("Apple");
        list.add("Banana");
        list.add("Cherry");
        list.add("Apple");  // Duplicates allowed
        
        System.out.println(list.get(1));  // Banana
        System.out.println(list.size());  // 4
        
        list.remove("Banana");
        System.out.println(list);  // [Apple, Cherry, Apple]
        
        // Sort
        Collections.sort(list);
        System.out.println(list);  // [Apple, Apple, Cherry]
    }
}
```

### LinkedList

- Backed by a **doubly linked list**
- Fast insertions/deletions at head/tail: O(1); indexed middle insertion requires O(n) traversal
- Slow random access: O(n)
- Implements both `List` and `Deque`

```java
LinkedList<Integer> ll = new LinkedList<>();
ll.addFirst(1);
ll.addLast(3);
ll.add(1, 2);  // Insert at index 1
System.out.println(ll);  // [1, 2, 3]

ll.removeFirst();
ll.removeLast();
System.out.println(ll);  // [2]
```

### ArrayList vs LinkedList - Comparison Table

| Feature | ArrayList | LinkedList |
|---------|-----------|------------|
| Internal Structure | Dynamic Array | Doubly Linked List |
| Random Access | O(1)  | O(n)  |
| Insertion at a given middle index | O(n) shifting | O(n) traversal; O(1) relink after locating node |
| Memory overhead | Low | High (node pointers) |
| Implements Deque | No | Yes |
| Thread-safe | No | No |
| Best for | Read-heavy | Insert/Delete-heavy |

^arraylist-vs-linkedlist

---

### 1.1.2 Set — HashSet and TreeSet

The Set interface prevents duplicate elements. It does not promise a universal iteration order: HashSet gives no order guarantee, while TreeSet keeps elements sorted by natural ordering or a Comparator. Use HashSet for membership checks when order is irrelevant; use TreeSet when sorted traversal or range operations are required. Mutating an element in a way that changes its hash/equality or sort order while it is inside a set can break lookup behavior.

### HashSet

- Backed by **HashMap**
- **No ordering** of elements
- O(1) average for add, remove, contains
- Allows one `null`

```java
Set<String> hs = new HashSet<>();
hs.add("Mango");
hs.add("Apple");
hs.add("Mango");  // Duplicate - ignored
System.out.println(hs);  // [Apple, Mango] or [Mango, Apple] - no order
System.out.println(hs.size());  // 2
```

### TreeSet

- Backed by **Red-Black Tree**
- Elements stored in **sorted (natural) order**
- O(log n) for add, remove, contains
- Does NOT allow `null`

```java
TreeSet<Integer> ts = new TreeSet<>();
ts.add(5); ts.add(1); ts.add(3);
System.out.println(ts);  // [1, 3, 5] - sorted!
System.out.println(ts.first());  // 1
System.out.println(ts.last());   // 5
```

### LinkedHashSet

- Backed by **LinkedHashMap**
- Maintains **insertion order**
- O(1) average performance
- Allows one `null`

```java
LinkedHashSet<String> lhs = new LinkedHashSet<>();
lhs.add("Banana"); lhs.add("Apple"); lhs.add("Cherry");
System.out.println(lhs);  // [Banana, Apple, Cherry] - insertion order!
```

### Set Implementations Comparison

| Feature | HashSet | TreeSet | LinkedHashSet |
|---------|---------|---------|---------------|
| Order | None | Sorted | Insertion |
| Time Complexity | O(1) | O(log n) | O(1) |
| Null allowed | Yes (one) | No | Yes (one) |
| Implements | Set | SortedSet, NavigableSet | Set |
| Backed by | HashMap | TreeMap | LinkedHashMap |

---

### 1.1.3 Map — HashMap, Hashtable and TreeMap

The Map interface associates a unique key with a value. A second `put` for the same key replaces the old value, which is why a grade lookup can use student ID as its key. Map is a separate hierarchy from Collection. HashMap offers average constant-time lookup without ordering, while TreeMap orders keys and typically takes logarithmic time. These bounds assume suitable key/hash behavior.

### HashMap

- Backed by **hash table**
- Keys are **unordered**
- One `null` key, multiple `null` values
- O(1) average for get/put

```java
Map<String, Integer> hm = new HashMap<>();
hm.put("Alice", 90);
hm.put("Bob", 75);
hm.put("Charlie", 85);
hm.put("Alice", 95);  // Key "Alice" updated - no duplicate keys

System.out.println(hm.get("Bob"));  // 75
System.out.println(hm.containsKey("Charlie"));  // true

// Iterating
for (Map.Entry<String, Integer> entry : hm.entrySet()) {
    System.out.println(entry.getKey() + " → " + entry.getValue());
}
```

### TreeMap

- Backed by **Red-Black Tree**
- Keys stored in **sorted order**
- O(log n) for get/put
- No `null` keys

```java
TreeMap<String, Integer> tm = new TreeMap<>();
tm.put("Banana", 2);
tm.put("Apple", 5);
tm.put("Cherry", 1);
System.out.println(tm);  // {Apple=5, Banana=2, Cherry=1} - sorted by key
System.out.println(tm.firstKey());  // Apple
System.out.println(tm.lastKey());   // Cherry
```

### Hashtable

`Hashtable` is a legacy synchronized map. Unlike `HashMap`, it rejects `null` keys and values. Synchronizing its individual methods does not make a multi-step sequence such as “check then put” atomic without additional coordination. It appears in the official syllabus because older Java APIs expose it; a new concurrent map commonly uses a more suitable `ConcurrentHashMap` when its semantics fit.

```java
Hashtable<String, Integer> marks = new Hashtable<>();
marks.put("Asha", 90);
System.out.println(marks.get("Asha")); // 90
// marks.put(null, 1); // NullPointerException
```

### LinkedHashMap

- Maintains **insertion order** or **access order**
- Used to build LRU Cache (access-order mode)

```java
LinkedHashMap<String, Integer> lhm = new LinkedHashMap<>();
lhm.put("First", 1);
lhm.put("Second", 2);
lhm.put("Third", 3);
System.out.println(lhm);  // {First=1, Second=2, Third=3}
```

### Map Implementations Comparison

| Feature | HashMap | TreeMap | LinkedHashMap |
|---------|---------|---------|---------------|
| Key Order | None | Sorted | Insertion/Access |
| Null Key | Yes (one) | No | Yes |
| Performance | O(1) avg | O(log n) | O(1) avg |
| Thread-safe | No | No | No |
| Backed by | Hash Table | Red-Black Tree | Hash Table + LinkedList |

---

## Supplementary — Queue and Deque

### Queue Interface

==Queue== follows **FIFO** (First In First Out). Key methods:
- `offer()` / `add()` - insert
- `poll()` / `remove()` - remove head
- `peek()` / `element()` - view head

```java
Queue<String> queue = new LinkedList<>();
queue.offer("Task1");
queue.offer("Task2");
queue.offer("Task3");

System.out.println(queue.peek());   // Task1 (does not remove)
System.out.println(queue.poll());   // Task1 (removes it)
System.out.println(queue);          // [Task2, Task3]
```

### PriorityQueue

- Elements ordered by **priority** (natural or custom)

```java
PriorityQueue<Integer> pq = new PriorityQueue<>();  // Min-heap
pq.offer(5); pq.offer(1); pq.offer(3);
System.out.println(pq.poll());  // 1 (smallest first)
System.out.println(pq.poll());  // 3
```

### Deque (Double-Ended Queue)

==Deque== allows insertion/removal from **both ends**.

```java
Deque<String> dq = new ArrayDeque<>();
dq.addFirst("A");
dq.addLast("B");
dq.addFirst("Z");
System.out.println(dq);  // [Z, A, B]

dq.removeFirst();  // Z
dq.removeLast();   // B
System.out.println(dq);  // [A]
```

---

## 1.2 Interfaces

### 1.2.1 Comparator, Iterator and ListIterator

An iterator is a cursor for traversing values without exposing the data structure's internal nodes or array. Its `hasNext()` checks whether a value remains, and `next()` advances. The following example removes B through the iterator itself; removing through the list while using that iterator would invalidate many standard fail-fast iterators. Fail-fast behavior is a bug-detection aid, not a thread-safety guarantee.

==Iterator== provides a standard way to traverse any collection.

```java
List<String> list = new ArrayList<>(Arrays.asList("A", "B", "C", "D"));
Iterator<String> it = list.iterator();

while (it.hasNext()) {
    String s = it.next();
    if (s.equals("B")) {
        it.remove();  // Safe removal during iteration
    }
}
System.out.println(list);  // [A, C, D]
```

#### ListIterator

- Bidirectional iteration (for List only)

```java
ListIterator<String> lit = list.listIterator(list.size());
while (lit.hasPrevious()) {
    System.out.println(lit.previous());  // Backward traversal
}
```

> [!warning] ConcurrentModificationException
> Never use `list.remove()` while iterating with a `for-each` or `Iterator` - use `iterator.remove()` instead.

---

### Comparator and supplementary Comparable

#### Comparable - Natural Ordering

- Interface in `java.lang`
- Implement `compareTo()` in the class itself
- Defines the **default/natural sort order**

```java
class Student implements Comparable<Student> {
    String name;
    int marks;
    
    Student(String name, int marks) {
        this.name = name;
        this.marks = marks;
    }
    
    @Override
    public int compareTo(Student other) {
        return Integer.compare(this.marks, other.marks); // avoids overflow
    }
    
    @Override
    public String toString() {
        return name + "(" + marks + ")";
    }
}

// Usage
List<Student> students = new ArrayList<>();
students.add(new Student("Alice", 90));
students.add(new Student("Bob", 75));
students.add(new Student("Charlie", 85));

Collections.sort(students);
System.out.println(students);  // [Bob(75), Charlie(85), Alice(90)]
```

#### Comparator - Custom Ordering

- Interface in `java.util`
- External class or lambda - separates sorting logic from data class
- Allows **multiple sort orders**

```java
// Sort by name
Comparator<Student> byName = (s1, s2) -> s1.name.compareTo(s2.name);

// Sort by marks descending
Comparator<Student> byMarksDesc =
    (s1, s2) -> Integer.compare(s2.marks, s1.marks);

students.sort(byName);
System.out.println(students);  // Alphabetical

students.sort(byMarksDesc);
System.out.println(students);  // Marks descending

// Chaining comparators
students.sort(Comparator.comparing((Student s) -> s.marks)
                        .thenComparing(s -> s.name));
```

#### Comparable vs Comparator

| Feature | Comparable | Comparator |
|---------|------------|------------|
| Package | `java.lang` | `java.util` |
| Method | `compareTo(T o)` | `compare(T o1, T o2)` |
| Implementation | Inside the class | Outside (separate class/lambda) |
| Sort orders | Only one | Multiple possible |
| Use case | Natural ordering | Custom/multiple ordering |
| Modifies class | Yes | No |

^comparable-vs-comparator

---

### 1.2.2 Enumeration

`Enumeration` is an older traversal interface with `hasMoreElements()` and `nextElement()`. For example, `Hashtable.keys()` returns an Enumeration. Unlike Iterator it has no `remove()` operation. In modern collection code use Iterator/for-each unless an older API returns Enumeration.

```java
Hashtable<String, Integer> table = new Hashtable<>();
table.put("Asha", 90);
Enumeration<String> keys = table.keys();
while (keys.hasMoreElements()) {
    System.out.println(keys.nextElement()); // Asha
}
```

## Supplementary — Generics

==Generics== enable type-safe code by parameterizing classes, interfaces, and methods with type parameters.

### Generic Class

```java
class Box<T> {
    private T value;
    
    public Box(T value) { this.value = value; }
    
    public T getValue() { return value; }
    
    @Override
    public String toString() {
        return "Box[" + value + "]";
    }
}

// Usage
Box<Integer> intBox = new Box<>(42);
Box<String> strBox = new Box<>("Hello");

System.out.println(intBox.getValue());  // 42
System.out.println(strBox.getValue());  // Hello
```

### Generic Method

```java
public static <T extends Comparable<T>> T findMax(T[] arr) {
    if (arr.length == 0) throw new IllegalArgumentException("empty array");
    T max = arr[0];
    for (T item : arr) {
        if (item.compareTo(max) > 0) max = item;
    }
    return max;
}

// Usage
Integer[] ints = {3, 1, 4, 1, 5, 9};
String[] strs = {"banana", "apple", "cherry"};

System.out.println(findMax(ints));  // 9
System.out.println(findMax(strs));  // cherry
```

### Bounded Type Parameters

```java
// Upper bound - T must be Number or its subclass
public <T extends Number> double sum(List<T> list) {
    double total = 0;
    for (T item : list) total += item.doubleValue();
    return total;
}

// Wildcard - unknown type
public void printList(List<?> list) {
    for (Object o : list) System.out.print(o + " ");
}

// Upper bounded wildcard
public double sumList(List<? extends Number> list) {
    double total = 0;
    for (Number n : list) total += n.doubleValue();
    return total;
}
```

### Type Erasure

> [!note] Type Erasure
> At runtime, generic type information is **erased** by the compiler. `List<Integer>` and `List<String>` are both just `List` at runtime. This is why you cannot do `new T[]` or `instanceof List<Integer>`.

---

## Key Terms Summary

| Term | Definition |
|------|------------|
| ==Collection== | Main collection interface under Iterable; Map is separate |
| ==ArrayList== | Resizable array - fast random access |
| ==LinkedList== | Doubly linked list; cheap relink after a position is known |
| ==HashSet== | Unordered set backed by HashMap |
| ==TreeSet== | Sorted set backed by Red-Black Tree |
| ==HashMap== | Key-value store with hash-based lookup |
| ==Iterator== | Interface for traversing collections |
| ==Comparable== | Natural ordering - `compareTo()` |
| ==Comparator== | Custom ordering - `compare()` |
| ==Generics== | Type parameters for type-safe collections |

---

## Practice Questions

1. What is the difference between `ArrayList` and `LinkedList`? When would you prefer each?
2. How does `HashSet` prevent duplicate elements internally?
3. Explain the difference between `HashMap`, `TreeMap`, and `LinkedHashMap`.
4. What happens when you add a duplicate key to a `HashMap`?
5. Write a program to sort a list of `Employee` objects by salary using `Comparator`.
6. What is the difference between `Iterator` and `ListIterator`?
7. How do generics help achieve type safety in Java?
8. What is `ConcurrentModificationException` and how is it caused?
9. Explain `Comparable` vs `Comparator` with an example.
10. What is the time complexity of operations in `TreeMap` vs `HashMap`?

> [!question]- Check a practice answer
> For question 4, `put` with an equal key replaces that key's old value and returns the old value. The map still has one entry for the key. The meaning of “equal” depends on the key's `equals` and `hashCode` contract; changing a key after insertion can make it unreachable.

## References

[Java List](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/List.html) · [Enumeration](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/Enumeration.html) · [[02-Semester-VI/CS-351-MJ-T-Advanced-Java/Syllabus|Official syllabus]]. The snippets beyond the complete ArrayList demonstration were reviewed but not independently compiled as standalone programs.

---

## Navigation

- [[Overview]] | [[Syllabus]]
- ← Previous: (Start)
- → Next: [[Unit-2|Unit-2 - Multithreading]]
- [[Important-Questions]] | [[Revision]] | [[Interview-Prep]]

---
*CS-351-MJ-T Advanced Java | Unit 1 | Semester VI*
