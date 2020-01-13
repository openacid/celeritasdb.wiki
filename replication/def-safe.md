# Definition: safe

Some value(e.g. an instance or a relation or something else)
is **safe** if:
it has been populated to enough replicas
so that no process(command leader or recovery process) would never choose other
value for it to commit.
