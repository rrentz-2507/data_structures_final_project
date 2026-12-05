import heapq
import random
import time
from models import Actor, Theme
from max_heap import MaxHeap

def generate_test_data(n: int) -> list[tuple[float, Actor]]:
  """Generates N synthetic (score, Actor) pairs for benchmarking."""
  data = []
  for i in range(n):
    score = random.uniform(0.0, 10.0)
    actor = Actor(
        actor_id=i,
        name=f"Actor_{i}",
        traits={},
        past_genres=[],
    )
    data.append((score, actor))
  return data

def benchmark_custom_heap(data: list[tuple[float, Actor]]) -> tuple[float, float]:
  """Benchmarks custom MaxHeap insertion and extraction times."""
  heap = MaxHeap()
  start_time = time.perf_counter()
  for score, actor in data:
    heap.insert(score, actor)
  insert_time = time.perf_counter() - start_time

  start_time = time.perf_counter()
  while len(heap) > 0:
    heap.pop()
  extract_time = time.perf_counter() - start_time

  return insert_time, extract_time

def benchmark_heapq(data: list[tuple[float, Actor]]) -> tuple[float, float]:
  """Benchmarks Python's built-in heapq insertion and extraction times."""
  heap = []
  start_time = time.perf_counter()
  for score,actor in data:
    heapq.heappush(heap, (-score, actor))  # Negate score for max-heap behavior
  insert_time = time.perf_counter() - start_time
  start_time = time.perf_counter()
  while heap:
    heapq.heappop(heap)
  extract_time = time.perf_counter() - start_time
  return insert_time, extract_time

def main():
  sizes = [1000, 10000, 100000]
  header = (
      f"{'N':<10} | {'Custom Ins (s)':<15} | {'Custom Pop (s)':<15} |"
      f" {'heapq Ins (s)':<15} | {'heapq Pop (s)':<15}"
  )
  print(header)
  print("-" * len(header))

  for n in sizes:
    test_data = generate_test_data(n)
    custom_insert, custom_extract = benchmark_custom_heap(test_data)
    heapq_insert, heapq_extract = benchmark_heapq(test_data)

    print(
        f"{n:<10} | {custom_insert:<15.5f} | {custom_extract:<15.5f} | {heapq_insert:<15.5f} |"
        f" {heapq_extract:<15.5f}"
    )

if __name__ == "__main__":
  main()

