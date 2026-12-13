import pytest
from raft import Raft
from raft.state_machine import StateMachine
from raft.network import Network
from raft.leader_election import LeaderElection
from raft.log_compaction import LogCompaction

@pytest.fixture
def raft() -> Raft:
    state_machine = StateMachine(config_path='config.yaml')
    network = Network(nodes=[1, 2, 3])
    leader_election = LeaderElection(nodes=[1, 2, 3])
    log_compaction = LogCompaction(nodes=[1, 2, 3])
    return Raft(state_machine=state_machine, network=network, leader_election=leader_election, log_compaction=log_compaction)

@pytest.mark.parametrize('current_term', [1, 2, 3])
def test_tick(raft: Raft, current_term: int) -> None:
    raft.current_term = current_term
    raft.tick()
    assert raft.current_term > current_term