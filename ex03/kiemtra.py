from mamayman import reverse_code, is_symmetric

# muc 1: test dao chuoi
assert reverse_code("MOMO24") == "42OMOM"
assert reverse_code("ABC") == "CBA"
assert reverse_code("") == ""
print("pass muc 1")

# muc 2: test doi xung chan le
assert is_symmetric("121") == True
assert is_symmetric("7887") == True
assert is_symmetric("MOMO") == False
assert is_symmetric("123421") == False
print("pass muc 2")

# muc 3: test chuoi rong va 1 ky tu
assert is_symmetric("") == True
assert is_symmetric("A") == True
print("pass muc 3")

# muc 4: kiem tra khong dung lat cat dao nguoc
with open("mamayman.py", "r", encoding="utf-8") as f:
    code_text = f.read()
assert "[::-1]" not in code_text
assert "reversed(" not in code_text
print("pass muc 4 - xong het")