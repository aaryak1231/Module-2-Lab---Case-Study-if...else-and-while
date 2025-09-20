#Name: Aaryak Bashyal
#File name: case study.py
#Description: This app will take students names and gpa, and checks which students qualified for Deans List (3.5 or above), Which would qualify for Honor Roll (3.25 or above), and what if they dont qualify for both (below 3.25). The app will end the program if you press ZZZ.


def main():

# Loops until user enters ZZZ as the last name.

    while True:
        last_name = input("Enter Student's Last Name or type 'ZZZ' to stop: ")

# if user enters ZZZ, it will stop the loop and ends the program.

        if last_name.upper() == "ZZZ":
            print("Processing Complete. Thank you!")
            break

# asking student's first name.

        first_name = input("Enter Student's First Name: ")

        try:
            gpa = float(input("Please Enter Student's GPA Here: "))  # converting gpa into float number.
            
        except ValueError:

#if user enters something that is not a number, error will be shows and loop restarts.

            print("Please enter a valid GPA.")
            continue

# checking if GPA qualifies for Dean's List.

        if gpa >= 3.5:
            print(f"{first_name} {last_name} has made the Dean's List.")

# checking if GPA qualifies for Honor Roll.

        elif gpa >= 3.25:
            print(f"{first_name} {last_name} has made the Honor Roll.")

# extra: if GPA is below 3.25, student does not qualify.

        else:
            print(f"{first_name} {last_name} Does not qualify for deans list or Honor Roll.")

        
# this ensures the program only runs when it is executed directly.

if __name__ == "__main__":
    main()