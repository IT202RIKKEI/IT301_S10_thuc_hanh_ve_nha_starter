"""Phòng thi thử trực tuyến của Rikkei Learn (bài thực hành về nhà, Session 10).

Kiểm tra: python -m pytest -q test_phong_thi.py · Chạy thử: python phong_thi.py
"""
from collections import deque


class ExamRoom:
    """Một phòng thi: hàng chờ vào phòng, danh sách đang thi, nhật ký giới hạn số dòng."""

    def __init__(self, capacity, log_size=5):
        self.capacity = capacity                # số chỗ trong phòng
        self.waiting = deque()                  # hàng chờ: đầu hàng ở bên trái
        self.in_room = []                       # mã đang thi, theo thứ tự vào phòng
        # nhật ký: dòng cũ ở trái, dòng mới ở phải
        self.log = deque(maxlen=log_size)


def arrive(room: ExamRoom, code: str):
    """Thí sinh code đến: vào cuối hàng chờ, ghi nhật ký "DEN <code>". O(1)."""

    norm_code = code.strip().upper()
    # thêm vào cuối hàng
    room.waiting.append(norm_code)

    # ghi nhật ký
    room.log.append(f"DEN {norm_code}")


def rejoin(room: ExamRoom, code: str):
    """Thí sinh code đang thi bị rớt mạng: rời phòng, vào ĐẦU hàng chờ, ghi "LAI <code>", trả True.

    code không có trong phòng thì không làm gì, trả False.
    """
    norm_code = code.strip().upper()

    # kiểm tra mã thí sinh có đang thi không

    if norm_code not in room.in_room:
        return False

    # có thì đẩy vào đầu hàng chờ, và ra khỏi phòng thi
    room.in_room.remove(norm_code)
    room.waiting.appendleft(norm_code)

    # ghi log
    room.log.append(f"LAI {norm_code}")
    return True


def admit(room: ExamRoom):
    """Đưa thí sinh từ đầu hàng chờ vào phòng cho tới khi phòng đủ capacity người hoặc hàng chờ hết.

    Mỗi người vào ghi "VAO <code>". Trả về list mã vừa vào, theo thứ tự vào.
    """

    list_entry_students = []

    while len(room.in_room) < room.capacity and len(room.waiting) > 0:

        # lấy lần lượt sinh viên ở đầu ra
        student_to_entry = room.waiting.popleft()

        # thêm vào cuối phòng thi
        room.in_room.append(student_to_entry)

        # ghi log
        room.log.append(f"VAO {student_to_entry}")
        list_entry_students.append(student_to_entry)

    return list_entry_students


def finish(room: ExamRoom, code: str):
    """Thí sinh code nộp bài: rời phòng, ghi "NOP <code>", trả True. Không có trong phòng: trả False."""

    norm_code = code.strip().upper()
    if norm_code not in room.in_room:
        return False

    # nộp bài thành công
    room.in_room.remove(norm_code)
    room.log.append(f"NOP {norm_code}")
    return True


def recent_log(room: ExamRoom, k: int):
    """Trả về list tối đa k dòng nhật ký mới nhất, dòng mới nhất đứng trước. Không làm đổi nhật ký."""

    list_log = []
    stop = max(-1, len(room.log) - 1 - k)
    for i in range(len(room.log) - 1, stop, -1):
        list_log.append(room.log[i])

    return list_log


# Phần B: ghi Big-O thời gian dạng "O(1)", "O(n)", "O(n²)" (hoặc "O(n^2)"), n là số thí sinh trong hàng chờ.
ANSWERS = {
    # đưa một thí sinh vào đầu hàng chờ bằng room.waiting.appendleft(code)
    "appendleft_deque": "O(1)",
    # nếu hàng chờ là list Python: đưa vào đầu bằng insert(0, code)
    "insert_dau_list": "O(n)",
    # nếu hàng chờ là list Python: lấy hết n thí sinh bằng pop(0)
    "lay_het_bang_pop0": "O(n²)",
}


if __name__ == "__main__":
    room = ExamRoom(capacity=2, log_size=4)
    for code in ["HV2001", "HV2002", "HV2003"]:
        arrive(room, code)
    print("vào phòng:", admit(room), "| chờ:", list(room.waiting))
    print("HV2002 rớt mạng:", rejoin(room, "HV2002"), "| chờ:",
          list(room.waiting), "| đang thi:", room.in_room)
    print("vào phòng:", admit(room), "| nộp HV2001:", finish(
        room, "HV2001"), "| nộp HV9999:", finish(room, "HV9999"))
    print("HV2003 rớt mạng:", rejoin(room, "HV2003"),
          "| vào phòng:", admit(room), "| đang thi:", room.in_room)
    print("nhật ký mới nhất:", recent_log(room, 2))
    print("cả nhật ký:", recent_log(room, 10))
