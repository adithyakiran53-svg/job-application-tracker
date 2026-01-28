from database import create_table, add_application, view_application, update_status, delete_application


def show_menu():
    print("""
          Job Application Tracker
          1.add job application
          2.view job application
          3.Update application status
          4.delete application
          5.exit
          """)


def main():
    create_table()

    while True:
        show_menu()
        choice = input("enter your choice: ")

        if choice == "1":

            company = input("enter company name: ")
            role = input("enter job role: ")
            date = input("enter applied date (YYYY-MM-DD): ")
            status = input("enter status (Applied/Interview/Rejected/Offer): ")
            notes = input("enter note: ")

            add_application(company, role, date, status, notes)
            print("application added\n")

        elif choice == "2":
            application = view_application()

            if not application:
                print("no applications found.\n")
            else:
                for app in application:
                    print(f"""
                          Id: {app[0]}
                          Company:{app[1]}
                          Role:{app[2]}
                          Applied Date:{app[3]}
                          Status: {app[4]}
                          notes: {app[5]}
                          ----------------------
                          """)
        elif choice == "3":
            app_id = input("enter application ID to update: ")
            new_status = input(
                "enter new status (Applied/Interview/Rejected/Offer): ")

            update_status(app_id, new_status)
            print("updated succesfully")
        elif choice == "4":
            app_id = input("enter application id to delete: ")
            delete_application(app_id)
            print("application deleted\n")

        elif choice == "5":
            print("Exiting program.")
            break

        else:
            print("invalid choice u asshole.\n")


if __name__ == "__main__":
    main()
