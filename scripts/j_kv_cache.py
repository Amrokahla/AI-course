# Part J: what a KV cache saves in work and costs in memory, for an 8B model.

prompt, new = 2_000, 500
without = sum(prompt + t for t in range(1, new + 1))
with_kv = prompt + new
print(f"without a KV cache {without:>10,} token passes")
print(f"with a KV cache    {with_kv:>10,} token passes")
print(f"{without / with_kv:.0f} times less work")
print()

layers, kv_heads, head_dim, fp16 = 32, 8, 128, 2    # Llama 3 8B
per_token = 2 * layers * kv_heads * head_dim * fp16
print("KV cache per token:", per_token // 1024, "KiB")
for context in (1_000, 8_000, 128_000):
    print(f"{context:>8,} tokens  {per_token * context / 2**30:6.2f} GiB for one sequence")
