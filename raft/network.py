from __future__ import annotations
import random
from typing import List, Dict, Any
from threading import Thread, Lock

class Network:
    def __init__(self, nodes: List[int]) -> None:
        self.nodes = nodes
        self.lock = Lock()

    def tick(self) -> None:
        for node in self.nodes:
            self._send_heartbeat(node)
            self._send_append_entries(node)

    def _send_heartbeat(self, node: int) -> None:
        with self.lock:
            print(f'Sending heartbeat to node {node}')
            # Simulate network delay
            time.sleep(random.random())

    def _send_append_entries(self, node: int) -> None:
        with self.lock:
            print(f'Sending append entries to node {node}')
            # Simulate network delay
            time.sleep(random.random())