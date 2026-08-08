from dataclasses import dataclass


@dataclass
class Violation:

    rule: str

    message: str
