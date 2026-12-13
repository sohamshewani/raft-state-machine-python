all:
	@echo 'Building RAFT state machine with Python...'
	make -C raft
	make -C tests

raft:
	@echo 'Building RAFT module...'
	make -C raft/requirements.txt
	make -C raft

tests:
	@echo 'Running tests...'

test_raft:
	@echo 'Running raft tests...'
	make -C tests/test_raft.py

test_state_machine:
	@echo 'Running state machine tests...'
	make -C tests/test_state_machine.py

.PHONY: all raft tests test_raft test_state_machine