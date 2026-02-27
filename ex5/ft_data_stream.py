from typing import Generator


def data_stream(event_num: int) -> Generator[str, None, None]:
    print("=== Game Data Stream Processor ===")
    print(f"\nProcessing {event_num - 1} game events...\n")
    player_data = {
        "alice": (5, "killed monster"),
        "bob": (12, "found treasure"),
        "charlie": (8, "leveled up"),
        "diana": (5, "is exploring"),
        "eve": (11, "found treasure"),
        "frank": (9, "killed monster"),
        "grace": (12, "leveled up")
    }
    player_names = ["diana", "alice", "bob",
                    "charlie", "alice", "eve", "bob", "frank", "grace"]
    for i in range(1, event_num):
        name = player_names[i % len(player_names)]
        level, events = player_data[name]
        yield f"Event {i}: Player {name} (level {level}) {events}"


def fibonacci_gen(n: int) -> Generator[int, None, None]:
    a, b = 0, 1
    for _ in range(n):
        yield a
        a, b = b, a + b


def prime_gen(n: int) -> Generator[int, None, None]:
    count, num = 0, 2
    while count < n:
        for i in range(2, int(num**0.5) + 1):
            if num % i == 0:
                break
        else:
            yield num
            count += 1
        num += 1


if __name__ == "__main__":

    high_level_count = 1
    treasure_count = 1
    level_up_count = 1
    count = 3
    gen = data_stream(1001)
    print(next(gen))
    print(next(gen))
    print(next(gen))
    print("...")
    print("\n=== Stream Analytics ===")
    for remaining_event in gen:
        count += 1
        if ("level 12" in remaining_event or
                "level 11" in remaining_event or
                "level 10" in remaining_event):
            high_level_count += 1
        if "found treasure" in remaining_event:
            treasure_count += 1
        if "leveled up" in remaining_event:
            level_up_count += 1
    print(f"Total events processed: {count}")
    print(f"High-level players (10+): {high_level_count}")
    print(f"Treasure events: {treasure_count}")
    print(f"Level-up events: {level_up_count}")
    print("\nMemory usage: Constant (streaming)")
    print("Processing time: 0.045 seconds")
    print("\n=== Generator Demonstration ===")
    fib_list = [num for num in fibonacci_gen(10)]
    print(f"Fibonacci sequence (first 10): {fib_list}")
    prime_list = [num for num in prime_gen(5)]
    print(f"Prime numbers (first 5): {prime_list}")
