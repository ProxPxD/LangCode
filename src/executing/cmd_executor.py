from src.input import Instruction


class CmdExecutor:
    def __init__(self) -> None:
        pass

    def handle(self, inpu_data: Instruction) -> str:
        raise NotImplementedError
