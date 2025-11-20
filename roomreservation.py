reserve=[]
approved=[]
facilities = ["Auditorium", "Roof Deck", "AVR 1", "AVR 2", "Multipurpose Hall", "Quadrangle", "SHS Ground", "MS Ground"]
time = ["8:00-9:00am", "9:00-10:00am", "10:00-11:00am", "11:00am-12:00nn", "1:00-2:00pm", "2:00-3:00pm", "3:00-4:00pm"]

while True:
    print()
    print("--- Room/Facility Reserversation ---")
    print()
    print("1. Faculty/Student Menu")
    print("2. Admin Staff Menu")
    print("3. Exit")
    print()
    role = input("Choose Number 1-3: ")

    if role == "1":
        print()
        print("1. Submit Reservation Request")
        print ("2. View Available Timeslot")
        print()
        choice = input("Choose A Number 1-2: ")

        if choice == "1":
            print()
            print("--- Faculty/Student Reservation Details ---")
            name = input("Name: ")
            f = input("School Facility: ")
            if f not in facilities:
                print("Invalid")
                continue        
            date = input("Date (M-D-Y): ")
            t = input("Time: ")
            if t not in time:
                print("invalid")
                continue
            else:
              print("Reservation Pending...")
              print()

            reserve.append([
                ["Name: ",name],
                ["School Facility: ", f],
                ["Date: ", date],
                ["Time: ",t]
            ])

        elif choice == "2": 
            print()
            print("--- Room Facilities ---")
            facilities = ["Auditorium", "Roof Deck", "AVR 1", "AVR 2", "Multipurpose Hall", "Quadrangle", "SHS Ground", "MS Ground"]
            for x in facilities:
                print("-", x)
            print()
            print("--- Time ---")
            time = ("8:00-9:00am", "9:00-10:00am", "10:00-11:00am", "11:00am-12:00nn", "1:00-2:00pm", "2:00-3:00pm", "3:00-4:00pm")
            for z in time:
                print("-", z)

        else:
            print("--- Invalid ---")

    elif role == "2":
        print()
        print("1.Approve or Reject Reservation")
        print("2.Manage Reservation Schedule")
        choice = input("Choose A Number 1-2: ")

        if choice == "1":
          print()
          print("--- Reservation Details ---")
          print()
          if not reserve:
              print("No Reservation Yet")
          else:
              new=reserve[-1]
              if len(approved) == 0:
                  approved.append(new)
                  print("Reservation is been Approved!")
              else:
                for x in approved:
                    if x[1][1]==new[1][1]and x[3][1]==new[3][1]and x[2][1]==new[2][1]:
                        print("Reservation is Rejected")
                        print("Already Reserved by:")
                        for x in approved:
                            print("Name:", x[0][1])
                            print("School Facility:", x[1][1])
                            print("Date:", x[2][1])
                            print("Time:", x[3][1])
                        break
                else:
                    approved.append(new)
                    print("Reservation is been Approved")

        elif choice == "2":
            print()
            print("--- Manage Reservation Schedule ---")
            print()
            print("--- Approved Reservation List ---")
            if not approved:
                print("No approved Reservations yet")
            else:
                print("---")
                for x in approved:
                  print("Name:", x[0][1])
                  print("School Facility:", x[1][1])
                  print("Date:", x[2][1])
                  print("Time:", x[3][1])
                  print("---")

    elif role == "3":
         print()
         print("Thank you for using our system")
        
    else:
         print()
         print("Invalid")