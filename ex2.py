class Caesar:

    def __init__(self, key, text=None):
        """构造函数"""
        self.key = int(key)  # 密钥
        self.text = text  # 文本

    def encrypt(self):
        """加密函数"""
        encrypted = ""
        for char in self.text:  # 逐字符遍历明文
            # 限制在A-Z之间，模26的运算
            encrypted += chr((ord(char) + self.key - 65) % 26 + 65)
        # 返回密文
        return encrypted

    def decrypt(self):
        """解密函数"""
        decrypted = ""
        for char in self.text:  # 逐字符遍历密文
            # 限制在A-Z之间，模26的运算
            decrypted += chr((ord(char) - self.key - 65) % 26 + 65)
        # 返回明文
        return decrypted


if __name__ == "__main__":
    key = input("请输入密钥：")
    text = input("请输入文本：")
    print("*" * 30)
    print("1\t加密")
    print("2\t解密")
    print("*" * 30)
    while True:
        choice = input("请输入您的选择：")
        if choice == "1":
            # 加密，输入的为明文
            NewCaesar = Caesar(key, text)
            print(NewCaesar.encrypt())  # 输出密文
            break

        elif choice == "2":
            # 解密，输入的为密文
            NewCaesar = Caesar(key, text)
            print(NewCaesar.decrypt())  # 输出明文
            break

        else:
            # 错误选择
            print("无效选择！请重新输入...")
