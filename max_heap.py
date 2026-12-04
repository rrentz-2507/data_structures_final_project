from casting_engine import Actor, Theme

class MaxHeap:
  def __init__(self):
    self.heap = []

  def _parent(self, i: int) -> int:

    return (i - 1) // 2

  def _left_child(self, i: int) -> int:

    return 2 * i + 1

  def _right_child(self, i: int) -> int:

    return 2 * i + 2

  def __len__(self) -> int:
    return len(self.heap)

  def insert(self, score: float, actor: Actor) -> None:
    """Inserts a new (score, actor.name, actor) item into the Max-Heap."""
    actor_score = (score, actor.name, actor)
    self.heap.append(actor_score)
    self._percolate_up(len(self.heap) -1)


  def _percolate_up(self, i: int) -> None:
    """Bubbles the element at index i up until the Max-Heap property is restored."""
    while i > 0:
      parent_index = self._parent(i)
      if self.heap[i][0] <= self.heap[parent_index][0]:
        return
      else:
        temp = self.heap[i]
        self.heap[i] = self.heap[parent_index]
        self.heap[parent_index] = temp
        i = parent_index

  def pop(self) -> tuple[float, str, Actor]:
    """Removes and returns the (score, name, actor) tuple with the highest score."""
    if len(self.heap) == 0:
       return None
    elif len(self.heap) == 1:
       return self.heap.pop()
    else:
       max_item = self.heap[0]
       self.heap[0] = self.heap.pop()
       self._percolate_down(0)
       return max_item

  def _percolate_down(self, i: int) -> None:
    """Bubbles the element at index i down until the Max-Heap property is restored."""
    while True:
      left = self._left_child(i)
      right = self._right_child(i)
      largest = i
      if left < len(self.heap) and self.heap[left] != None and self.heap[left] > self.heap[largest]:
        largest = left
      if right < len(self.heap) and self.heap[right] != None and self.heap[right] > self.heap[largest]:
        largest = right
      if largest == i:
        break
      else:
        temp = self.heap[i]
        self.heap[i] = self.heap[largest]
        self.heap[largest] = temp
        i = largest

  def get_top_k_actors(
    self, theme_key: str, k: int
  ) -> list[tuple[float, Actor]]:
    """Returns the top K actors for a given theme ordered by highest match score."""
    actors = self.score_all_actors(theme_key)
    heap = MaxHeap()
    for score,actor in actors:
      heap.insert(score,actor)
    results = []
    for _ in range(min(k, len(heap))):
      score, name, actor = heap.pop()
      results.append((score, actor))
    return results