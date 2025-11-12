import json
import time
import hyperloglog


def exact_count(filename: str) -> int:
    ips = set()
    with open(filename, "r", encoding="utf-8") as f:
        for line in f:
            try:
                data = json.loads(line)
                ip = data.get("remote_addr")
                if ip:
                    ips.add(ip)
            except json.JSONDecodeError:
                continue
    return len(ips)


def hll_count(filename: str, error_rate: float = 0.01) -> int:
    hll = hyperloglog.HyperLogLog(error_rate)  
    with open(filename, "r", encoding="utf-8") as f:
        for line in f:
            try:
                data = json.loads(line)
                ip = data.get("remote_addr")
                if ip:
                    hll.add(ip)
            except json.JSONDecodeError:
                continue
    return len(hll)


def main():
    filename = "lms-stage-access.log"

    start_exact = time.time()
    exact_result = exact_count(filename)
    exact_time = time.time() - start_exact

    start_hll = time.time()
    hll_result = hll_count(filename)
    hll_time = time.time() - start_hll

    
    print("\nРезультати порівняння:")
    print(f"{'':20s} {'Точний підрахунок':20s} {'HyperLogLog':20s}")
    print(f"{'Унікальні елементи':20s} {float(exact_result):<20.1f} {float(hll_result):<20.1f}")
    print(f"{'Час виконання (сек.)':20s} {exact_time:<20.2f} {hll_time:<20.2f}")


if __name__ == "__main__":
    main()