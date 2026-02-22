import random
import time
import sys

# Rekürsiyon derinliğini Quick Sort için artırıyoruz
sys.setrecursionlimit(20000)


# ============================================================================
# VERİ ÜRETİMİ
# ============================================================================

def generate_student_records(size=10000):
    """
    Rastgele öğrenci kayıtları oluşturur.
    Minimum 10.000 kayıt gereksinimini karşılar.
    """
    first_names = ["Ali", "Ayşe", "Mehmet", "Fatma", "Ahmet", "Zeynep", "Mustafa", "Elif", "Can", "Selin"]
    last_names = ["Yılmaz", "Kaya", "Demir", "Şahin", "Çelik", "Aydın", "Öztürk", "Arslan"]

    students = []
    for _ in range(size):
        students.append({
            'ID': random.randint(10000, 99999),
            'Name': f"{random.choice(first_names)} {random.choice(last_names)}",
            'Score': random.randint(0, 100)
        })
    return students


# ============================================================================
# SIRALAMA ALGORİTMALARI (Exam Score - Ascending)
# ============================================================================

def bubble_sort_by_score(arr):
    """
    Optimize edilmiş Bubble Sort. Zaman Karmaşıklığı: O(n^2)[cite: 36, 51].
    """
    data = list(arr)
    n = len(data)

    for i in range(n):
        swapped = False
        for j in range(0, n - i - 1):
            if data[j]['Score'] > data[j + 1]['Score']:
                data[j], data[j + 1] = data[j + 1], data[j]
                swapped = True
        if not swapped:
            break
    return data


def quick_sort_by_score(arr):
    """
    Quick Sort (Divide and Conquer). Ortalama Zaman Karmaşıklığı: O(n log n)[cite: 40, 51].
    """
    if len(arr) <= 1:
        return arr

    pivot = arr[len(arr) // 2]['Score']
    left = [x for x in arr if x['Score'] < pivot]
    middle = [x for x in arr if x['Score'] == pivot]
    right = [x for x in arr if x['Score'] > pivot]

    return quick_sort_by_score(left) + middle + quick_sort_by_score(right)


# ============================================================================
# ARAMA ALGORİTMALARI (Student ID)
# ============================================================================

def linear_search_by_id(arr, target_id):
    """O(n) - Student ID üzerinden doğrusal arama[cite: 30, 51]."""
    for student in arr:
        if student['ID'] == target_id:
            return student
    return None


def quick_sort_by_id(arr):
    """Binary Search için ID'ye göre ön sıralama[cite: 31]."""
    if len(arr) <= 1:
        return arr
    pivot = arr[len(arr) // 2]['ID']
    left = [x for x in arr if x['ID'] < pivot]
    middle = [x for x in arr if x['ID'] == pivot]
    right = [x for x in arr if x['ID'] > pivot]
    return quick_sort_by_id(left) + middle + quick_sort_by_id(right)


def binary_search_by_id(sorted_arr, target_id):
    """O(log n) - Sıralı listede Binary Search[cite: 31, 51]."""
    low = 0
    high = len(sorted_arr) - 1

    while low <= high:
        mid = (low + high) // 2
        if sorted_arr[mid]['ID'] == target_id:
            return sorted_arr[mid]
        elif sorted_arr[mid]['ID'] < target_id:
            low = mid + 1
        else:
            high = mid - 1
    return None


# ============================================================================
# PERFORMANS TESTİ (ORTALAMA HESAPLAMA)
# ============================================================================

def run_performance_test(size=10000, trials=10):
    """
    Algoritmaları birden fazla kez çalıştırıp ortalama süreyi hesaplar.
    """
    print(f"\n--- TEST BAŞLATILIYOR (Veri Boyutu: {size}, Deneme Sayısı: {trials}) ---")

    # Tüm testler için aynı veri seti kullanılır
    base_data = generate_student_records(size)

    # -------------------- SORTING TESTS --------------------

    bubble_times = []
    quick_times = []

    print("Sıralama testleri yapılıyor...")
    for _ in range(trials):
        # Her denemede sırasız verinin kopyasını kullanıyoruz
        test_data = list(base_data)

        # Bubble Sort Ölçümü
        start = time.perf_counter()
        _ = bubble_sort_by_score(test_data)
        bubble_times.append(time.perf_counter() - start)

        # Quick Sort Ölçümü
        start = time.perf_counter()
        _ = quick_sort_by_score(test_data)
        quick_times.append(time.perf_counter() - start)

    avg_bubble = sum(bubble_times) / trials
    avg_quick = sum(quick_times) / trials

    print(f"\n[SIRALAMA SONUÇLARI - ORTALAMA]")
    print(f"Bubble Sort Ortalama Süre : {avg_bubble:.4f} saniye")
    print(f"Quick Sort Ortalama Süre  : {avg_quick:.4f} saniye")
    print(f"Quick Sort, Bubble Sort'tan {avg_bubble / avg_quick:.1f} kat daha hızlıdır.")

    # -------------------- SEARCHING TESTS --------------------

    # Arama testi için rastgele bir ID seçelim
    target_id = base_data[random.randint(0, size - 1)]['ID']
    linear_times = []
    binary_times = []

    # Binary search için veriyi bir kez ID'ye göre sıralıyoruz (arama süresine dahil etmiyoruz)
    sorted_by_id = quick_sort_by_id(list(base_data))

    print("\nArama testleri yapılıyor...")
    for _ in range(trials):
        # Linear Search Ölçümü
        start = time.perf_counter()
        _ = linear_search_by_id(base_data, target_id)
        linear_times.append(time.perf_counter() - start)

        # Binary Search Ölçümü
        start = time.perf_counter()
        _ = binary_search_by_id(sorted_by_id, target_id)
        binary_times.append(time.perf_counter() - start)

    avg_linear = sum(linear_times) / trials
    avg_binary = sum(binary_times) / trials

    print(f"\n[ARAMA SONUÇLARI - ORTALAMA]")
    print(f"Hedef Student ID: {target_id}")
    print(f"Linear Search Ortalama Süre : {avg_linear:.6f} saniye")
    print(f"Binary Search Ortalama Süre : {avg_binary:.6f} saniye")
    if avg_binary > 0:
        print(f"Binary Search, Linear Search'ten {avg_linear / avg_binary:.1f} kat daha hızlıdır.")


# ============================================================================
# MAIN
# ============================================================================

if __name__ == "__main__":
    # Ödev gereği 10.000 kayıt ve 10 deneme ortalaması [cite: 20, 45]
    run_performance_test(size=10000, trials=10)

