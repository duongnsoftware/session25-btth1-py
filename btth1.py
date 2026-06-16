class BankAccount:
   
    bank_name = "Vietcombank"
    transaction_fee = 2000

    def __init__(self, account_number: str, account_name: str):
        self.account_number = account_number
        self._account_name = account_name.strip().upper()
        self.__balance = 0  # private attribute

  
    @property
    def balance(self):
        return self.__balance

    @property
    def account_name(self):
        return self._account_name

    @account_name.setter
    def account_name(self, new_name: str):
        cleaned = new_name.strip()
        if not cleaned:
            print("Tên tài khoản không được để trống")
            return
        self._account_name = cleaned.upper()

   
    @staticmethod
    def validate_account_number(account_number: str) -> bool:
        return account_number.isdigit() and len(account_number) == 10

    @classmethod
    def update_transaction_fee(cls, new_fee: int):
        if new_fee < 0:
            print(f"Phí giao dịch không được âm\nPhí giao dịch hiện tại vẫn là {cls.transaction_fee:,} VND")
        else:
            cls.transaction_fee = new_fee
            print(f"Đã cập nhật phí giao dịch toàn hệ thống thành {cls.transaction_fee:,} VND")

   
    def deposit(self, amount: int):
        if amount <= 0:
            print("Số tiền giao dịch phải lớn hơn 0")
            return
        self.__balance += amount
        print(f"Nạp tiền thành công: +{amount:,} VND")
        print(f"Số dư mới: {self.balance:,} VND")


    def withdraw(self, amount: int):
        if amount <= 0:
            print("Số tiền giao dịch phải lớn hơn 0")
            return
        total = amount + BankAccount.transaction_fee
        if self.__balance < total:
            print("Giao dịch thất bại. Số dư không đủ để thanh toán số tiền và phí giao dịch")
            print(f"Số dư mới: {self.balance:,} VND")
            return
        self.__balance -= total
        print(f"Rút tiền thành công: -{amount:,} VND")
        print(f"Phí giao dịch: {BankAccount.transaction_fee:,} VND")
        print(f"Số dư mới: {self.balance:,} VND")

  
    def display_info(self):
        print("--- THÔNG TIN TÀI KHOẢN ---")
        print(f"Ngân hàng: {BankAccount.bank_name}")
        print(f"Số tài khoản: {self.account_number}")
        print(f"Tên chủ tài khoản: {self.account_name}")
        print(f"Số dư hiện tại: {self.balance:,} VND")
        print(f"Phí giao dịch: {BankAccount.transaction_fee:,} VND")



def main():
    current_account = None

    while True:
        print("\n===== VIETCOMBANK DIGIBANK SIMULATOR =====")
        print("1. Mở tài khoản mới")
        print("2. Xem thông tin tài khoản")
        print("3. Giao dịch Nạp / Rút tiền")
        print("4. Cập nhật Tên chủ tài khoản")
        print("5. Đổi phí giao dịch hệ thống")
        print("6. Thoát chương trình")
        print("==========================================")

        choice = input("Chọn chức năng (1-6): ")

        if choice == "1":
            print("--- MỞ TÀI KHOẢN MỚI ---")
            while True:
                acc_num = input("Nhập số tài khoản 10 chữ số: ")
                if BankAccount.validate_account_number(acc_num):
                    acc_name = input("Nhập tên chủ tài khoản: ")
                    current_account = BankAccount(acc_num, acc_name)
                    print("Mở tài khoản thành công!")
                    current_account.display_info()
                    break
                else:
                    print("Số tài khoản không hợp lệ!\nSố tài khoản phải gồm đúng 10 chữ số.")

        elif choice == "2":
            if current_account is None:
                print("Hệ thống chưa có thông tin tài khoản\nVui lòng mở tài khoản ở Chức năng 1 trước.")
            else:
                current_account.display_info()

        elif choice == "3":
            if current_account is None:
                print("Hệ thống chưa có thông tin tài khoản")
            else:
                print("--- GIAO DỊCH NẠP / RÚT TIỀN ---")
                print("1. Nạp tiền\n2. Rút tiền")
                trans_choice = input("Chọn loại giao dịch (1-2): ")
                try:
                    amount = int(input("Nhập số tiền giao dịch: "))
                except ValueError:
                    print("Số tiền không hợp lệ")
                    continue

                if trans_choice == "1":
                    current_account.deposit(amount)
                elif trans_choice == "2":
                    current_account.withdraw(amount)
                else:
                    print("Lựa chọn không hợp lệ")

        elif choice == "4":
            if current_account is None:
                print("Hệ thống chưa có thông tin tài khoản")
            else:
                print("--- CẬP NHẬT TÊN CHỦ TÀI KHOẢN ---")
                new_name = input("Nhập tên mới: ")
                current_account.account_name = new_name
                if new_name.strip():
                    print(f"Cập nhật thành công. Tên mới: {current_account.account_name}")

        elif choice == "5":
            print("--- ĐỔI PHÍ GIAO DỊCH HỆ THỐNG ---")
            print(f"Phí giao dịch hiện tại: {BankAccount.transaction_fee:,} VND")
            try:
                new_fee = int(input("Nhập phí giao dịch mới: "))
                BankAccount.update_transaction_fee(new_fee)
            except ValueError:
                print("Phí giao dịch không hợp lệ")

        elif choice == "6":
            print("Cảm ơn bạn đã sử dụng Vietcombank Digibank!")
            break

        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập từ 1-6.")


if __name__ == "__main__":
    main()
