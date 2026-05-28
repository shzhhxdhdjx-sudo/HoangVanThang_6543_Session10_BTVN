# 1. Input : Lựa chọn chức năng từ menu chính, Lựa chọn chức năng từ menu phụ, Tên bài hát người dùng nhập, Vị trí cần chèn hoặc xóa bài hát
# 2. Output: Thêm bài hát, Xem danh sách phát, Xóa bài hát, Sắp xếp & Trích xuất

# Giải pháp sử dụng List trong Python: Playlist là tập hợp các bài hát có thứ tự và có thể thay đổi liên tục trong quá trình sử dụng.
# Sử dụng vòng lặp while cho menu: Trong chương trình quản lý playlist, menu cần hiển thị liên tục để người dùng có thể sử dụng nhiều chức năng khác nhau mà không cần chạy lại chương trình
# Thuật toán chương trình sử dụng:
# List để lưu dữ liệu playlist
# while True để tạo menu lặp
# if-elif-else để phân nhánh chức năng
# try-except để xử lý lỗi nhập liệu

playlist = []
while True:
    print("\n========== PLAYLIST MUSIC SYSTEM ==========")
    print("1. Thêm bài hát vào danh sách phát")
    print("2. Xem danh sách phát")
    print("3. Xóa bài hát khỏi danh sách")
    print("4. Sắp xếp và Trích xuất danh sách")
    print("5. Thoát chương trình")

    while True:
        choice = input("Nhập lựa chọn của bạn: ")

        if choice.isdigit():
            choice = int(choice)
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số nguyên.")

    if choice == 1:

        print("\n===== THÊM BÀI HÁT =====")
        print("1. Thêm vào cuối danh sách")
        print("2. Chèn vào vị trí bất kỳ")

        while True:
            sub_choice = input("Nhập lựa chọn: ")

            if sub_choice.isdigit():
                sub_choice = int(sub_choice)
                break
            else:
                print("Lựa chọn không hợp lệ, vui lòng nhập số nguyên.")

        if sub_choice == 1:

            song_name = input("Nhập tên bài hát: ")

            playlist.append(song_name)

            print(f"Đã thêm bài hát '{song_name}' vào cuối danh sách.")
            print(f"Số lượng bài hát hiện tại: {len(playlist)}")

        elif sub_choice == 2:

            song_name = input("Nhập tên bài hát: ")

            while True:
                index = input("Nhập vị trí muốn chèn: ")

                if index.lstrip("-").isdigit():
                    index = int(index)
                    break
                else:
                    print("Lựa chọn không hợp lệ, vui lòng nhập số nguyên.")

            if index < 0 or index > len(playlist):
                print("Vị trí không hợp lệ.")
            else:
                playlist.insert(index, song_name)

                print(f"Đã chèn bài hát '{song_name}' vào vị trí {index}.")
                print(f"Số lượng bài hát hiện tại: {len(playlist)}")

        else:
            print("Lựa chọn không hợp lệ.")

    elif choice == 2:

        if len(playlist) == 0:
            print("Danh sách phát hiện đang trống!")

        else:
            print("\n===== DANH SÁCH PHÁT =====")

            for i in range(len(playlist)):
                print(f"{i + 1}. {playlist[i]}")

    elif choice == 3:

        if len(playlist) == 0:
            print("Danh sách phát hiện đang trống!")

        else:
            print("\n===== XÓA BÀI HÁT =====")
            print("1. Xóa theo tên bài hát")
            print("2. Xóa theo vị trí")

            while True:
                sub_choice = input("Nhập lựa chọn: ")

                if sub_choice.isdigit():
                    sub_choice = int(sub_choice)
                    break
                else:
                    print("Lựa chọn không hợp lệ, vui lòng nhập số nguyên.")

            if sub_choice == 1:

                song_name = input("Nhập tên bài hát cần xóa: ")

                if song_name not in playlist:
                    print("Không tìm thấy bài hát trong danh sách phát.")
                else:
                    playlist.remove(song_name)

                    print(f"Đã xóa bài hát '{song_name}' khỏi danh sách.")

            elif sub_choice == 2:

                while True:
                    index = input("Nhập vị trí cần xóa: ")

                    if index.lstrip("-").isdigit():
                        index = int(index)
                        break
                    else:
                        print("Lựa chọn không hợp lệ, vui lòng nhập số nguyên.")

                if index < 0 or index >= len(playlist):
                    print("Vị trí không hợp lệ.")
                else:
                    removed_song = playlist.pop(index)

                    print(f"Đã xóa bài hát '{removed_song}' khỏi danh sách.")

            else:
                print("Lựa chọn không hợp lệ.")

    elif choice == 4:

        if len(playlist) == 0:
            print("Danh sách phát hiện đang trống!")

        else:
            print("\n===== SẮP XẾP & TRÍCH XUẤT =====")
            print("1. Sắp xếp theo bảng chữ cái")
            print("2. Hiển thị 3 bài hát đầu tiên")

            while True:
                sub_choice = input("Nhập lựa chọn: ")

                if sub_choice.isdigit():
                    sub_choice = int(sub_choice)
                    break
                else:
                    print("Lựa chọn không hợp lệ, vui lòng nhập số nguyên.")

            if sub_choice == 1:

                playlist.sort()

                print("\nPlaylist sau khi sắp xếp:")

                for i in range(len(playlist)):
                    print(f"{i + 1}. {playlist[i]}")

            elif sub_choice == 2:

                first_three = playlist[:3]

                print("\n3 bài hát đầu tiên:")

                for i in range(len(first_three)):
                    print(f"{i + 1}. {first_three[i]}")

            else:
                print("Lựa chọn không hợp lệ.")

    elif choice == 5:

        print("Cảm ơn bạn đã sử dụng dịch vụ. Tạm biệt!")
        break

    else:
        print("Lựa chọn không hợp lệ.")