from __future__ import annotations
import yaml
from typing import List, Dict, Any

class StateMachine:
    def __init__(self, config_path: str) -> None:
        with open(config_path, 'r') as file:
            config = yaml.safe_load(file)
        self.commands = config['commands']

    def apply(self, entry: Dict[str, Any]) -> None:
        command = entry['command']
        args = entry['args']
        if command in self.commands:
            self.commands[command](**args)
        else:
            raise ValueError(f'Unknown command: {command}')