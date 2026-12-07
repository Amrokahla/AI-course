# Part G: a retry cap counted in memory resets on restart; counted on disk it does not.

from assistant.unattended.retries import AttemptCounter

counter = AttemptCounter("data/unattended/attempts.json")
counter.reset()
for process in (1, 2):              # process 2 is a restart
    memory = 0                      # a fresh process starts here
    for _ in range(2):
        memory, disk = memory + 1, counter.next()
    print(f"process {process}: memory {memory}, disk {disk}")
