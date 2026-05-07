from arcgis.gis import GIS
import csv

gis = GIS("Pro")
csv_file_path = r'pathtoyourfile.csv'

with open(csv_file_path) as csv_file_input:
    csv_input = csv.reader(csv_file_input, delimiter=",")
    for row in csv_input:
        print(str(row[0]))

        # Try to find the User with the specified Name. If found, delete the User
        user_by_name = gis.users.get(str(row[0]))

        if user_by_name:
            print(" - Deleting...")
            user_by_name.delete()
        else:
            # If user could not be found by name; search by email, and delete if a single member is found.
            users_by_email = [user for user in gis.users.search() if user.email == str(row[1])]
            if len(users_by_email) == 1:
                print(" - Deleting...")
                users_by_email[0].delete()
            elif len(users_by_email) > 1:
                print(" - More than one user found with the specified email")
            else:
                print(" - No user found with the name or email specified")