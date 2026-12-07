# Parts C and H: the three shapes as plain structure, and who picks what runs next in each.

from assistant.multi.shapes import Shapes

task = ["search", "read", "check", "answer"]
for shape in Shapes().all():
    who = [w for w, _ in shape(task)]
    print(f"{shape.__name__:13} {len(set(who))} actors, {len(who)} steps, "
          f"next step chosen by: {sorted(set(who))}")
