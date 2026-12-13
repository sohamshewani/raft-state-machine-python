import pytest
from raft.state_machine import StateMachine

@pytest.fixture
def state_machine() -> StateMachine:
    return StateMachine(config_path='config.yaml')

@pytest.mark.parametrize('command, args', [('echo', {'message': 'Hello, world!'}), ('increment', {'value': 1})])
def test_apply(state_machine: StateMachine, command: str, args: Dict[str, Any]) -> None:
    state_machine.apply({command: args})
    assert state_machine.commands[command].called