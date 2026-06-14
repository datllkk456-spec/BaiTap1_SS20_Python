# (1) PHÂN TÍCH LỖI

# Lỗi 1: ZeroDivisionError
# Xảy ra khi Deaths = 0.
# Ví dụ:
# (15 + 10) / 0
# Python không cho phép chia cho 0 nên chương trình bị dừng.

# Lỗi 2: ValueError
# Xảy ra khi dữ liệu không thể chuyển sang kiểu int.
# Ví dụ:
# int("ba")
# Chuỗi "ba" không phải số nên phát sinh ValueError.

# Đổi tên biến theo chuẩn Clean Code:
# ds -> player_stats_list
# x -> player_stats
# n -> player_name
# k -> kills
# d -> deaths
# a -> assists

# Lợi ích của việc tách hàm calculate_kda():
# - Tuân thủ nguyên tắc DRY
# - Dễ tái sử dụng
# - Dễ bảo trì
# - Dễ kiểm thử
# - Hàm chính ngắn gọn hơn


player_stats_list = [
    ("Faker", "10", "2", "8"),
    ("ShowMaker", "15", "0", "10"),
    ("Chovy", "12", "ba", "5")
]


def calculate_kda(kills, deaths, assists):
    """
    Tính chỉ số KDA theo công thức:
    KDA = (Kills + Assists) / Deaths
    """
    return (kills + assists) / deaths


def process_player_stats(player_stats_list):
    print("--- BẢNG XẾP HẠNG KDA ---")

    for player_stats in player_stats_list:
        player_name = player_stats[0]

        try:
            kills = int(player_stats[1])
            deaths = int(player_stats[2])
            assists = int(player_stats[3])

            kda = calculate_kda(kills, deaths, assists)

            print(f"{player_name}: KDA = {kda:.2f}")

        except ZeroDivisionError:
            print(f"{player_name}: KDA Hoàn hảo (Perfect Game)!")
            continue

        except ValueError:
            print(f"{player_name}: Lỗi dữ liệu không hợp lệ!")
            continue

process_player_stats(player_stats_list)
