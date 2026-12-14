import timeit
from phong_thi import ExamRoom
from ai_phong_thi import move_all_to_backup


def bench(n, repeats=5):
    def run_once():
        room = ExamRoom(capacity=10)
        room.waiting.extend([f"HV{i}" for i in range(n)])
        move_all_to_backup(room)

    total_sec = timeit.timeit(run_once, number=repeats)
    return (total_sec / repeats) * 1000  # đổi sang ms


prev = None
for n in (25_000, 50_000, 100_000):
    ms = bench(n)
    ratio = f"{ms / prev:.2f}x" if prev else "-"
    print(f"n = {n:<7} | {ms:8.2f} ms | tỉ lệ: {ratio}")
    prev = ms
