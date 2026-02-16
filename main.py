from ui import show_title, show_menu
from auth import register_user, login_user, load_users
from otp import generate_otp, verify_otp
from email_service import send_otp_email

def main():
    show_title()

    while True:
        show_menu()
        choice = input("Select option: ")

        if choice == "1":
            username = input("Enter username: ")
            password = input("Enter password: ")
            email = input("Enter email: ")

            success, message = register_user(username, password, email)
            print(message)

        elif choice == "2":
            username = input("Enter username: ")
            password = input("Enter password: ")

            success, message = login_user(username, password)
            print(message)

            if success:
                users = load_users()
                user_email = users[username]["email"]

                otp = generate_otp(username)

                email_success, email_message = send_otp_email(user_email, otp)
                print(email_message)

                if email_success:
                    user_input_otp = input("Enter OTP: ")
                    otp_success, otp_message = verify_otp(username, user_input_otp)
                    print(otp_message)

                    if otp_success:
                        print("Login Successful! Welcome.")

        elif choice == "3":
            print("Exiting...")
            break

        else:
            print("Invalid option")

if __name__ == "__main__":
    main()
