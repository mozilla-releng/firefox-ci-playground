from taskgraph.transforms.base import TransformSequence
from taskgraph.util.schema import Schema


class HelloSchema(Schema, forbid_unknown_fields=False, kw_only=True):
    noun: str


transforms = TransformSequence()
transforms.add_validate(HelloSchema)


@transforms.add
def add_noun(config, tasks):
    for task in tasks:
        noun = task.pop("noun").capitalize()
        task["description"] = f"Prints 'Hello {noun}'"

        env = task.setdefault("worker", {}).setdefault("env", {})
        env["NOUN"] = noun

        yield task
