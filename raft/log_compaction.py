from __future__ import annotations
import time
from typing import List, Dict, Any
from threading import Thread, Lock

class LogCompaction:
    def __init__(self, nodes: List[int]) -> None:
        self.nodes = nodes
        self.lock = Lock()

    def tick(self) -> None:
        for node in self.nodes:
            self._compact_log(node)

    def _compact_log(self, node: int) -> None:
        with self.lock:
            print(f'Compacting log for node {node}')
            # Simulate log compaction process
            time.sleep(random.random())