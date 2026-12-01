# Tool-result cache: same tool, same arguments, same result — only for tools on the allow-list.

import json

CACHEABLE = {"search_corpus", "read_document"}   # never: get_time, get_price, send_email


class ToolCache:
    def __init__(self):
        self.store, self.hits, self.misses = {}, 0, 0

    def call(self, name, args, run_tool):
        if name not in CACHEABLE:
            return run_tool(name, args)
        key = (name, json.dumps(args, sort_keys=True))
        if key in self.store:
            self.hits += 1
        else:
            self.misses += 1
            self.store[key] = run_tool(name, args)
        return self.store[key]
