from __future__ import annotations
import time
from typing import List, Dict, Any
from threading import Thread, Lock

class LeaderElection:
    def __init__(self, nodes: List[int]) -> None:
        self.nodes = nodes
        self.lock = Lock()

    def tick(self) -> None:
        for node in self.nodes:
            self._run_election(node)

    def _run_election(self, node: int) -> None:
        with self.lock:
            print(f'Starting election for node {node}')
            # Simulate election process
            time.sleep(random.random())