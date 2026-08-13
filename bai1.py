import bcrypt
def hash_password(password: str) -> str: 
    slat = bcrypt.gensalt()

    hashed = bcrypt.hashpw(password.encode() , slat)

    return hashed.decode()

print(hash_password("Rikkei@123"))

def verify_password(plain_password: str, hashed_password: str) -> bool: 
    
    return bcrypt.checkpw(plain_password.encode(),hashed_password.encode())

hashed = hash_password("Rikkei@123")

print("Hashed:", hashed)


print(verify_password("Rikkei@123", hashed))
print(verify_password("123456", hashed))
"""
1. Không nên lưu mật khẩu trực tiếp vào database vì dễ bị sao chép và nhận diện 
2. vì khi băm sẽ ngẫu nhiên tạo sao các chuỗi mã khác nhau vì vậy có thể băm nhiều lần 
3. Salt làm cho cùng một password tạo ra các hash khác nhau, khiến Rainbow Table được xây dựng trước trở nên 
khó/không hiệu quả và làm việc dò hàng loạt hash trở nên tốn kém hơn.
"""