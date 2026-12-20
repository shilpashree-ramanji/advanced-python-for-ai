# Module 01 --- Python Internals and Memory Management

## Theory, Real-World Scenarios, and Relevance to AI Engineering

**Purpose:** A single theory and revision guide for all 11 concepts in
Module 01. Use it alongside the separate `.py` hands-on labs. This file
explains what each concept means, where it appears in real software, and
why it matters in AI Engineering.

------------------------------------------------------------------------

## 1. Python Object Model

### What it means

In Python, integers, strings, lists, dictionaries, functions, and class
instances are objects. A variable is best understood as a **name bound
to an object**, not a box that physically contains a value.

Every object has: - **Identity:** which object it is; inspect with
`id(obj)`. - **Type:** what kind of object it is; inspect with
`type(obj)`. - **Value:** the data represented by the object.

Two names can refer to the same object, or to different objects with
equal values.

### Real-world scenario

Two components in a document-processing service receive the same
configuration dictionary. If one changes a setting in place, the other
component sees that change because both names refer to the same object.

### Why it matters in AI Engineering

AI applications pass request objects, prompt settings, retrieved chunks,
tool arguments, and conversation state between components. Understanding
identity helps diagnose unexpected shared state and bugs where one
component's changes affect another.

**Remember:** `==` compares values; `is` checks identity. Use `is None`
for a `None` check.

------------------------------------------------------------------------

## 2. Mutable and Immutable Objects

### What it means

A **mutable** object can be changed after creation: lists, dictionaries,
and sets are common examples.

An **immutable** object cannot have its value changed after creation:
integers, floats, and strings are examples. A tuple is immutable as a
container, but it can contain a mutable object such as a list.

**Mutation** changes an existing object. **Rebinding** makes a name
refer to another object. Passing an object to a function passes a
reference to that object; Python does not automatically copy it.

### Real-world scenario

A RAG pipeline has a list of retrieved chunks. A filtering function
removes an item in place. Every other component holding that same list
reference sees the changed list. A function that creates and returns a
new list avoids changing the original.

### Why it matters in AI Engineering

This appears when modifying conversation history, filtering retrieved
chunks, updating tool arguments, managing shared configuration, and
preparing inference batches. Unexpected mutation can make an agent
behave inconsistently.

------------------------------------------------------------------------

## 3. Shallow Copy and Deep Copy

### What it means

A **shallow copy** creates a new outer container but retains references
to nested objects. A **deep copy** recursively copies nested objects
where supported, producing a more independent object structure.

``` python
import copy

original = {
    "document": "report.pdf",
    "generation": {"temperature": 0.2}
}

shallow = copy.copy(original)
deep = copy.deepcopy(original)
```

With `shallow`, the outer dictionary is new but the nested `generation`
dictionary is shared. With `deep`, the nested dictionary is copied too.

Deep copying is not always appropriate: it can be expensive, and some
custom objects or resources cannot meaningfully be copied.

### Real-world scenario

You create a variant of an LLM request with a different temperature. If
you shallow-copy the outer request dictionary, changing its nested
generation setting may also change the original request.

### Why it matters in AI Engineering

Copying decisions affect prompt templates, request payloads, agent state
snapshots, conversation history, and document metadata. Copy only what
needs to be independent; deep-copying huge document or embedding
structures can waste CPU and memory.

------------------------------------------------------------------------

## 4. Reference Counting in CPython

### What it means

CPython primarily uses **reference counting** to manage object lifetime.
When references to an object are added or removed, its reference count
generally changes. When the count reaches zero, CPython can usually
deallocate the object.

Important details: - `del name` removes a name binding; it does not
directly mean "destroy this object." - The object remains alive if other
references still point to it. - `sys.getrefcount(obj)` temporarily adds
a reference because the object is passed as an argument. - Exact counts
depend on the runtime and context. - CPython has special cases,
including immortal objects.

### Real-world scenario

A document is removed from the current request but remains in a cache
and a session store. Those references keep it alive.

### Why it matters in AI Engineering

Long-running APIs, agent sessions, in-memory caches, and document
workers can retain large objects longer than expected. Unintended
references can cause memory use to grow over time.

------------------------------------------------------------------------

## 5. Garbage Collection and Reference Cycles

### What it means

Reference counting alone cannot reclaim an unreachable group of objects
that refer to one another. For example, object A refers to B and B
refers back to A. Even after the rest of the application loses access to
both, their internal references remain.

CPython has a cyclic garbage collector that can detect and reclaim
certain **unreachable cycles among tracked objects**.

-   A reachable cycle is not garbage.
-   The collector does not collect every object or every kind of
    allocation.
-   `gc.collect()` requests collection; it does not guarantee that
    process memory immediately decreases.

### Real-world scenario

A workflow component retains a callback, while the callback owner
retains the component. If the whole group becomes unreachable, cyclic GC
may reclaim it. If a global registry still points to it, it remains
reachable.

### Why it matters in AI Engineering

Agent workflows, callbacks, event handlers, session managers, and caches
can form complex object graphs. Knowing how cycles work helps
distinguish a normal cycle from unintended object retention.

------------------------------------------------------------------------

## 6. Python Memory Management

### What it means

Python manages objects through its own memory-management system. In
CPython, objects are allocated from a private heap using allocation
strategies that make common allocations efficient.

Useful tools: - `sys.getsizeof(obj)` reports **shallow size**, not the
full size of all referenced objects. - `tracemalloc` tracks many Python
memory allocations, helping identify where traced memory is allocated. -
`tracemalloc` is not the same as total process resident memory and does
not include every native allocation. - Freeing an object does not
guarantee that the process immediately returns memory to the operating
system; an allocator may retain memory for reuse. - Allocation details
are CPython implementation details and can vary by version and build.

### Real-world scenario

An ingestion job loads 200,000 documents, builds transformed copies, and
creates embedding payloads. Multiple large representations coexist and
produce a high memory peak. Processing in batches can reduce the peak.

### Why it matters in AI Engineering

Memory awareness matters when embedding large collections, parsing
files, batching model requests, processing images or audio, handling
concurrent requests, and deploying services under container memory
limits.

**Practical principle:** Measure before optimizing. Reduce unnecessary
copies, retain fewer intermediate objects, and process large inputs
incrementally when measurements show a need.

------------------------------------------------------------------------

## 7. Stack, Heap, and Python Function Frames

### What it means

Stack and heap are useful concepts, but the statement "all local
variables are on the stack and all objects are on the heap" is not a
precise description of Python implementation.

A Python function call has an execution frame containing information
such as local names and execution state. Those names can refer to Python
objects managed by Python's memory system.

Useful tools: - `locals()` shows the current local namespace. -
`inspect.currentframe()` can inspect the current Python frame. -
Tracebacks show the chain of active calls when an exception occurs.

### Real-world scenario

An API request calls a RAG function, which calls a retriever, reranker,
and model client. A traceback helps identify where a failure happened
across that call chain.

### Why it matters in AI Engineering

This helps debug nested agent execution, API endpoints, retrieval and
generation steps, recursion, and unexpected local state. Use frame
inspection mainly for diagnostics, not ordinary application logic.

------------------------------------------------------------------------

## 8. Global Interpreter Lock (GIL) and Threading

### What it means

In traditional GIL-enabled CPython, the **Global Interpreter Lock**
allows only one thread at a time to execute Python bytecode within an
interpreter.

Threads are still useful: - They can overlap while another thread waits
for I/O. - Blocking I/O commonly releases the GIL. - Some native
extensions release the GIL while doing work. - Threads do not
automatically speed up CPU-bound pure-Python code on a traditional
GIL-enabled build. - Free-threaded CPython builds are available in
modern Python versions; behaviour and compatibility depend on the build
and extensions.

### Real-world scenario

An AI service calls an embedding API, vector database, and LLM provider.
Much of the time is spent waiting for network responses, so concurrency
can overlap those waits.

A large pure-Python CPU calculation may not become faster just by adding
threads on a traditional GIL-enabled build.

### Why it matters in AI Engineering

Choose the execution model based on workload: - **I/O-bound:** async I/O
or threads can help. - **CPU-bound pure Python:** consider processes or
suitable native libraries. - **Model inference:** performance also
depends on runtime, hardware, native code, and workload.

------------------------------------------------------------------------

## 9. LEGB and Namespace Resolution

### What it means

When Python resolves a name inside a function, it follows **LEGB**:

1.  **Local:** current function.
2.  **Enclosing:** enclosing function scopes.
3.  **Global:** module namespace.
4.  **Built-in:** Python built-ins.

`global` declares that assignment targets a module-level name.
`nonlocal` declares that assignment targets a name in an enclosing
function scope.

A **closure** is a function that retains access to names from its
enclosing scope after the enclosing function has returned.

Important nuance: class scope is not simply an enclosing lexical scope
for methods. A method does not automatically look up a bare name in the
class body as an enclosing function variable.

### Real-world scenario

A retry helper is configured with a maximum retry count. A closure can
retain configuration and a counter between calls. Shared mutable closure
state must be considered carefully if multiple requests or threads use
it.

### Why it matters in AI Engineering

LEGB and closures appear in decorators for retry, logging and caching;
configurable tool functions; prompt builders; dependency factories;
callbacks; and agent workflows.

------------------------------------------------------------------------

## 10. Python Bytecode and Execution Internals

### What it means

In CPython, source code is compiled into an intermediate instruction
format called **bytecode**, which the Python virtual machine executes.

The `dis` module can disassemble functions. A function's code object
exposes metadata such as: - `co_name`: function or code-block name -
`co_argcount`: positional argument count - `co_varnames`: local variable
and parameter names

Bytecode is version-specific, is not native machine code, and may differ
across Python implementations.

### Real-world scenario

You compare two small implementations and inspect their CPython bytecode
with `dis.dis()`. This can help you learn what CPython compiles, but
profiling the actual workload is usually more useful for performance
work.

### Why it matters in AI Engineering

It builds understanding of Python execution and introspection. It is
foundational knowledge; you do not need to inspect bytecode for every
RAG or agent application.

------------------------------------------------------------------------

## 11. Memory Optimization and `__slots__`

### What it means

A normal Python class instance commonly stores attributes in an instance
dictionary, accessible through `obj.__dict__`.

A class can declare `__slots__` to specify a fixed set of instance
attributes. This can avoid a per-instance dictionary and may reduce
memory use when creating many instances.

``` python
class Document:
    __slots__ = ("document_id", "status")

    def __init__(self, document_id, status):
        self.document_id = document_id
        self.status = status
```

A slotted instance normally cannot accept an undeclared attribute unless
a `__dict__` slot is included or inherited.

Trade-offs: - A subclass without slots may regain an instance
dictionary. - Weak-reference support may require including
`__weakref__`. - Slots do not guarantee a meaningful memory improvement
in every workload. Measure realistic objects and collections.

Other memory-conscious practices include generators, batching, avoiding
unnecessary deep copies, and releasing references when no longer needed.

### Real-world scenario

A metadata service creates hundreds of thousands of small objects with
fixed fields such as document ID, source, page number, and status.
Slotted classes may reduce per-instance overhead.

### Why it matters in AI Engineering

Document metadata, chunk descriptors, request metadata, tool-result
wrappers, and workflow-state records can exist in very large numbers.
Slots may help when the data shape is fixed and measurements justify the
change.

------------------------------------------------------------------------

# Putting It Together --- A Production RAG Scenario

Imagine building a production RAG application:

1.  **Object model:** API, retriever, and prompt builder pass request
    and document objects between components.
2.  **Mutability:** A filter may mutate a shared list of retrieved
    chunks unless it returns a new list.
3.  **Copying:** A request variant may need a deep copy of nested
    generation settings.
4.  **Reference counting:** A cache or session can keep a large document
    alive after a request finishes.
5.  **Garbage collection:** Unreachable cycles in callback or workflow
    structures may be reclaimed by cyclic GC.
6.  **Memory management:** Loading every document and intermediate
    payload at once can cause high memory use; batching can help.
7.  **Frames:** Tracebacks help debug failures across nested retrieval
    and generation calls.
8.  **GIL and concurrency:** Network calls to embedding and LLM services
    can overlap; CPU-bound Python work needs a different strategy.
9.  **LEGB and closures:** Decorators and configurable helpers use
    closures and namespace lookup.
10. **Bytecode:** `dis` helps explore CPython compilation; profilers
    should guide optimization.
11. **Slots:** Fixed-shape metadata objects may benefit from lower
    instance overhead when measurements justify it.

------------------------------------------------------------------------

# Module 01 --- Interview and Revision Questions

1.  What is the difference between a Python name and an object?
2.  What is the difference between `is` and `==`?
3.  Explain mutation versus rebinding with a list example.
4.  Why can changing a nested dictionary in a shallow copy also change
    the original?
5.  What does `del variable` actually do?
6.  Why can reference counting alone not reclaim an unreachable
    reference cycle?
7.  What is the difference between `sys.getsizeof()` and `tracemalloc`?
8.  Why is the stack/heap explanation of Python locals an
    oversimplification?
9.  Why can threads help I/O-bound workloads on traditional GIL-enabled
    CPython?
10. Explain LEGB and the difference between `global` and `nonlocal`.
11. What does `dis.dis()` show, and why can its output change between
    Python versions?
12. What does `__slots__` change, and what are its trade-offs?

# Module 01 --- Learning Outcome Checklist

-   [ ] I can reason about object identity and references.
-   [ ] I can predict mutation, rebinding, and copying behaviour.
-   [ ] I can explain object lifetime and cyclic garbage collection.
-   [ ] I can measure Python allocations and explain measurement
    limitations.
-   [ ] I can debug function execution and name resolution.
-   [ ] I can choose a sensible concurrency approach for I/O-bound and
    CPU-bound work.
-   [ ] I can inspect CPython bytecode at a basic level.
-   [ ] I can evaluate whether `__slots__` is useful.

**Remember:** You do not need to memorize every CPython implementation
detail. You need to understand the behaviour well enough to write,
debug, and optimize reliable Python services that support AI workloads.
