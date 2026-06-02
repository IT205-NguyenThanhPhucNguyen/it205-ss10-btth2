playlist = ["Shape of You", "Blinding Lights", "Perfect"]

while True:
    print("\n========== MENU QUẢN LÝ DANH SÁCH PHÁT ==========")
    print("1. Thêm bài hát vào danh sách phát")
    print("2. Xem danh sách phát")
    print("3. Xóa bài hát khỏi danh sách")
    print("4. Sắp xếp và trích xuất danh sách")
    print("5. Thoát chương trình")
    print("==================================================")
    
    choice = input("Nhập lựa chọn của bạn: ")
    
    match choice:
        case "1":
            print("\n--- THÊM BÀI HÁT ---")
            print("1. Thêm vào cuối danh sách")
            print("2. Chèn vào vị trí cụ thể")      
            sub_choice = input("Nhập lựa chọn: ")
            if sub_choice not in ["1", "2"]:
                print("Lựa chọn không hợp lệ, vui lòng nhập số nguyên")
                continue
                
            song_name = input("Nhập tên bài hát: ")
            
            if sub_choice == "1":
                playlist.append(song_name)
                print(f"Đã thêm thành công! Số lượng bài hát hiện tại: {len(playlist)}")
                
            elif sub_choice == "2":
                try:
                    index = int(input("Nhập vị trí (index) muốn chèn: "))
                    if index < 0 or index > len(playlist):
                        print("vị trí không hợp lệ.")
                    else:
                        playlist.insert(index, song_name)
                        print(f"Đã chèn thành công! Số lượng bài hát hiện tại: {len(playlist)}")
                except ValueError:
                    print("Lựa chọn không hợp lệ, vui lòng nhập số nguyên")
                    
        case "2":
            if len(playlist) == 0:
                print("Danh sách phát hiện đang trống!")
            else:
                print("\n--- DANH SÁCH PHÁT ---")
                for index, song in enumerate(playlist):
                    print(f"{index + 1}. {song}")
                print(f"\nTổng số bài hát: {len(playlist)}")
                
        case "3":
            if len(playlist) == 0:
                print("Danh sách phát hiện đang trống!")
                continue
            delete_name = input("Nhập tên bài hát muốn xóa: ")
            if delete_name in playlist:
                playlist.remove(delete_name)
                print(f"Đã xóa bài hát [{delete_name}] khỏi danh sách.")
            else:
                print("Không tìm thấy bài hát trong danh sách phát.")
                
        case "4":
            if len(playlist) == 0:
                print("Danh sách phát hiện đang trống!")
                continue
            print("\n--- SẮP XẾP VÀ TRÍCH XUẤT DANH SÁCH ---")
            print("1. Sắp xếp danh sách phát theo bảng chữ cái A-Z")
            print("2. Hiển thị 3 bài hát đầu tiên")
            sub_choice = input("Nhập lựa chọn: ")
            
            match sub_choice:
                case "1":
                    playlist.sort()
                    print("Đã sắp xếp danh sách phát theo thứ tự A-Z thành công!")
                case "2":
                    print("\n--- 3 BÀI HÁT ĐẦU TIÊN ---")
                    top_songs = playlist[:3]
                    for index, song in enumerate(top_songs):
                        print(f"{index + 1}. {song}")
                case _:
                    print("Lựa chọn không hợp lệ, vui lòng nhập số nguyên")
                    
        case "5":
            print("Thoát chương trình!")
            break
            
        case _:
            print("Lựa chọn không hợp lệ, vui lòng nhập số nguyên")