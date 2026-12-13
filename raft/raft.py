from __future__ import annotations
import time
from typing import List, Dict, Any, Optional
from dataclasses import dataclass, field
from raft.state_machine import StateMachine
from raft.network import Network
from raft.leader_election import LeaderElection
from raft.log_compaction import LogCompaction

@dataclass
class Raft:
    state_machine: StateMachine
    network: Network
    leader_election: LeaderElection
    log_compaction: LogCompaction
    current_term: int = 0
    voted_for: Optional[int] = None
    log: List[Dict[str, Any]] = field(default_factory=list)
    commit_index: int = 0
    last_applied: int = 0

    def tick(self) -> None:
        self.network.tick()
        self.leader_election.tick()
        self.log_compaction.tick()
        self._apply_log()

    def _apply_log(self) -> None:
        while self.last_applied < self.commit_index:
            entry = self.log[self.last_applied]
            self.state_machine.apply(entry)
            self.last_applied += 1
