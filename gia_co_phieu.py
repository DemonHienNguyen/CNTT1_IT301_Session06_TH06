"""Nghiệp vụ theo dõi giá đóng cửa một mã cổ phiếu trên ứng dụng SSI iBoard (dùng để học phân tích dữ liệu, không phải khuyến nghị đầu tư).

Giá đóng cửa các phiên lưu trong list số nguyên (đồng), phiên cũ trước, phiên mới sau; phiên đánh số từ 1.
"""
import sys
import timeit

SAMPLE = [97500, 98200, 96800, 95400, 99100, 101300, 100200, 102800, 101900, 103500]


def make_prices():
    """Có sẵn. Trả về bản sao giá 10 phiên mẫu của mã FPT."""
    return SAMPLE[:]


def make_big_prices(n):
    """Có sẵn. Giá giả lập n phiên."""
    return [50000 + (k * 7919) % 30000 for k in range(n)]


def money(amount):
    """Có sẵn. 103500 -> "103.500đ"."""
    return f"{amount:,}".replace(",", ".") + "đ"


def add_price(prices, text):
    """Thêm giá phiên mới vào cuối, trả về số phiên. Giá phải là số nguyên từ 1.000 đến 10.000.000, sai báo
    ValueError("Giá phải là số nguyên từ 1.000 đến 10.000.000")."""
    # raise NotImplementedError
    try:
        value = int(text)
    except ValueError:
        raise ValueError("Giá phải là số nguyên từ 1.000 đến 10.000.000")
    if value > 10000000 or value < 1000:
        raise ValueError("Giá phải là số nguyên từ 1.000 đến 10.000.000")
    prices.append(value)
    return len(prices)
        


def recent_average(prices, k):
    """(list k giá gần nhất theo thứ tự phiên, giá trung bình làm tròn xuống); k lớn hơn số phiên thì lấy tất cả; rỗng trả ([], None)."""
    # raise NotImplementedError
    if not prices:
        return ([], None)
    recent_prices = prices[-k:]
    return (recent_prices, sum(recent_prices) // len(recent_prices))


def best_trade(prices):
    """Mua một lần rồi bán ở một phiên SAU đó: bộ (phiên mua, phiên bán, lãi) với lãi lớn nhất (phiên đánh số từ 1).
    Nhiều cách cùng lãi thì chọn phiên bán sớm nhất, rồi phiên mua sớm nhất. Không có cách nào lãi (> 0) trả None.
    Một lượt duyệt, bộ nhớ phụ O(1)."""
    if len(prices) < 2:
        return None 
    min_sold = prices[0]
    min_index = 0
    best = None 
    for best_index in range(1, len(prices)):
        profit = prices[best_index] - min_sold
        if profit > 0 and (best is None or profit > best[2]):
            best = (min_index + 1, best_index + 1, profit)
        if min_sold > prices[best_index]:
            min_sold = prices[best_index]
            min_index = best_index
    return best

    # raise NotImplementedError

# print(best_trade(make_prices()))

def benchmark(sizes, number=5):
    """Với từng n trong sizes, trên make_big_prices(n): đo bằng timeit một lần best_trade (ms) và lấy sys.getsizeof của list giá.
    Trả về list bộ (n, ms, byte)."""
    # raise NotImplementedError
    rows = []
    for n in sizes:
        prices = make_big_prices(n)
        second_trade = timeit.timeit(
            lambda: best_trade(prices),
            number= number
        )
        type_of = sys.getsizeof(prices)
        rows.append((n, ((second_trade * 1000) / number), type_of))
    return rows
print(benchmark((50000, 100000, 200000)))