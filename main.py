import json
from datetime import datetime



def save_tasks():
    with open("tasks.json", "w") as file:
        json.dump(tasks, file, indent=4)



def load_tasks():
    try:
        with open("tasks.json", "r") as file:
            return json.load(file)

    except FileNotFoundError:
        return []


tasks = load_tasks()


while True:

    print("============== TO-DO-LIST =================")


    print("1. Add new Task.")
    print("2. view all Task.")
    print("3. Search Task.")
    print("4. Filter Task.")
    print("5. Update Task.")
    print("6. Delete Task.")
    print("7. Mark Task as Completed.")
    print("8. View pending Task.")
    print("9. View Completed Task.")
    print("10. Exit.")

    try:
        choice = int(input("Enter your choice: "))

    except ValueError:
        print("Please Enter numeric choice.")
        continue

    if choice < 1 or choice > 10:
        print("Invalid Choice, please Enter valid choice (1 to 10)")



    elif choice == 1:
        print("Adding new Task...")


        try:
            task = {
                "id" : int(input("Enter the ID: ")),
                "title" : input("Enter the title: ").strip().lower(),
                "category" : input("Enter the category: ").strip().lower(),
                "priority" : input("Enter the priority: ").strip().lower(),
                "due_date" : input("Enter the due_date: "),
                "completed" : False
            }

            try:
                date = datetime.strptime(task["due_date"], "%Y-%m-%d")

                if task["due_date"] != date.strftime("%Y-%m-%d"):
                    raise ValueError

                if task["id"] < 1:
                    print("Task id must be positive.")

                else:
                    if not task["title"] or not task["category"] or not task["priority"]:
                        print("fields cannot be empty.")

                    else:
                        found = False


                        for item in tasks:
                            if task["id"] == item["id"]:
                                found = True
                                break

                        if not found:
                            tasks.append(task)
                            save_tasks()
                            print("Task added successfully.")

                        else:
                            print("ID already exist, please try again with another ID")


            except ValueError:
                print("Invalid date format.")
                print("please Enter valid date format.")

        except ValueError:
            print("Wrong ID.")
            print("Please Enter numeric ID.")





    elif choice == 2:
        print("Here is Your total task...")

        found = False

        for item in tasks:
            print(item)
            found = True

        if not found:
            print("NO item found in tasks list.")








    elif choice == 3:

        print("============ Searching Tasks... ===============")

        print("1. Search with ID.")
        print("2. Search with title.")
        print("3. Search with Category.")
        print("4. Search with priority.")
        print("5. Search with due_date.")


        try:
            search_method = int(input("Enter the number of search method: "))

            if search_method < 1 or search_method > 5:
                print("search method must be (1 to 5)")

            elif search_method == 1:
                print("You want to search by ID...")


                try:
                    ID = int(input("Enter the ID: "))

                    found = False

                    for item in tasks:
                        if item["id"] == ID:
                            found = True
                            print(item)

                    if not found:
                        print("NO such task with this ID.")

                except ValueError:
                    print("Wrong ID, please Enter numeric ID.")




            elif search_method == 2:
                print("You want to search by title...")

                search_title = input("Enter the title: ").strip().lower()

                found = False

                for item in tasks:
                    if item["title"].lower() == search_title:
                        found = True
                        print(item)

                if not found:
                    print("item not found........")


            elif search_method == 3:
                print("Your want to search task by category...")

                search_category = input("Enter the category: ").strip().lower()

                found = False

                for item in tasks:
                    if item["category"].lower() == search_category:
                        found = True
                        print(item)

                if not found:
                    print("Task not found.....")



            elif search_method == 4:
                print("You want to search task by priority...")

                search_priority = input("Enter the priority: ").strip().lower()

                found = False

                for item in tasks:
                    if item["priority"].lower() == search_priority:
                        found = True
                        print(item)

                if not found:
                    print("task not found with this priority......")



            elif search_method == 5:
                print("You want to search task by date...")

                try:
                    search_date = input("Enter the date: ").strip()

                    date = datetime.strptime(search_date, "%Y-%m-%d")

                    if search_date != date.strftime("%Y-%m-%d"):
                        raise ValueError

                    else:
                        found = False
                        for item in tasks:
                            if item["due_date"] == search_date:
                                found = True
                                print(item)

                        if not found:
                            print("Task not found with this date.......")

                except ValueError:
                    print("Wrong date, please Enter the valid date.")

        except ValueError:
            print("Please Enter the numeric Search method option.") 




    elif choice == 4:
        print("============ Filter Task... ============")

        print("1. Filter by category.")
        print("2. Filter by priority.")
        print("3. Filter by Completion.")
        print("4. Filter by due_date.")

        try:
            Filter_option = int(input("Enter Filter method: "))

            valid = False

             
            if Filter_option < 1 or Filter_option > 4:
                print("Filter option must be (1 to 4)")


            elif Filter_option == 1:
                print("You want to Filter task by category...")

                
                Filter_category = input("Enter the Fitler value: ").strip().lower()


                found = False
                for item in tasks:
                    if item["category"].lower() == Filter_category:
                        found = True
                        print(item)


                if not found:
                    print("item not found with this category.")

                


            elif Filter_option == 2:
                print("You want to Filter task by priority...")

                Filter_priority = input("Enter the Filter value: ").strip().lower()

                found = False

                for item in tasks:
                    if item["priority"].lower() == Filter_priority:
                        found = True
                        print(item)


                if not found:
                    print("item not found with this priority.")



            elif Filter_option == 3:
                print("You want to Filter Task by It's Completion...")

                Filter_completion = input("Enter the completion status: ").strip().lower()

                found = False
                valid = True

                if Filter_completion == "true":
                    Filter_completion = True
                
                elif Filter_completion == "false":
                    Filter_completion = False
                
                else:
                    print("Please Enter True or False.")
                    valid = False
                    

                if valid:

                    for item in tasks:
                        if item["completed"] == Filter_completion:
                            print(item)
                            found = True

                    if not found:
                        print("No task found with this completion.")




            elif Filter_option == 4:
                print("You want to Filter Task by due_dates...")

                try:
                    dates = input("Enter the date: ").strip()

                    date = datetime.strptime(dates, "%Y-%m-%d")

                    if dates != date.strftime("%Y-%m-%d"):
                        raise ValueError

                    found = False

                    for item in tasks:
                        if item["due_date"] == dates:
                            print(item)
                            found = True

                    if not found:
                        print("No item found with this date.")


                except ValueError:
                    print("Invalid date! Please enter date in YYYY-MM-DD format.")

        except ValueError:
            print("Invalid Option, Please Enter numeric Filter option...")


                    

    elif choice == 5:
        print("================ UPDATE TASK ==============")

        print("1. Update ID.")
        print("2. Update title.")
        print("3. Update category.")
        print("4. Update priority.")
        print("5. Update completion.")
        print("6. Update due_date.")

        try:
            update_option = int(input("Enter the update option (1 to 6): "))

            if update_option < 1 or update_option > 6:
                print("Invalid update option, please try with valid update option from (1 to 6).")


            elif update_option == 1:
                print("You want update the task ID...")

                try:
                    ID = int(input("Enter the ID you want to update: "))


                    found = False
                    for item in tasks:
                        if item["id"] == ID:
                            print(item)
                            found = True


                            updated_ID = int(input("Enter the updated ID: "))

                            if updated_ID < 1:
                                print("ID must be a positive number.")

                            elif updated_ID == item["id"]:
                                print("This is already the current ID.")
                                break

                            else:
                                duplicate = False

                                for other_item in tasks:
                                    if other_item["id"] == updated_ID:
                                        duplicate = True
                                        break

                                if duplicate:
                                    print("This ID already exists. Please try another ID.")

                                
                                else:
                                    item["id"] = updated_ID
                                    save_tasks()
                                    print(item)
                                    print("ID updated successfully.")
                                    break


                    if not found:
                        print("No task found with this ID.")

                except ValueError:
                    print("Invalid ID, please Enter valid ID.")





            elif update_option == 2:
                print("You want to update the tasks by it's title....")

                Title = input("Enter the title you want to change: ").strip().lower()

                if Title != "":
                    try:

                        Task_Id = int(input("Enter the ID: "))

                        updated_title = input("Enter the updated title: ").strip().lower()

                        if updated_title != "":
                            found = False

                            for item in tasks:
                                if item["title"].lower() == Title and item["id"] == Task_Id:
                                    found = True
                                    


                                    item["title"] = updated_title
                                    save_tasks()
                                    print(item)
                                    print("title updated successfully.")
                                    break


                            if not found:
                                print("No task found with this title.")

                        else:
                            print("Updated title cannot be empty.")

                    except ValueError:
                        print("Invalid ID, please Enter the valid ID.")

                else:
                    print("Title cannot be empty.")




            elif update_option == 3:
                print("You want to update the task by it's category...")

                Category = input("Enter the category you want to change: ").strip().lower()

                if Category != "":
                    try:
                        task_ID = int(input("Enter the task ID: "))

                        updated_category = input("Enter the updated category: ").strip().lower()

                        
                        if updated_category != "":
                            found = False

                            for item in tasks:
                                if item["category"].lower() == Category and item["id"] == task_ID:
                                    found = True

                                    item["category"] = updated_category
                                    save_tasks()
                                    print(item)
                                    print("Category updated successfully.")
                                    break
     

                            if not found:
                                print("No task found with this category and this ID.")   

                                
                        else:
                            print("updated Category cannot be empty.")


                    except ValueError:
                        print("Invalid taskk_ID, please enter numeric task ID.")

                else:
                    print("category cannot be empty.please Enter which category you want to change.")




            elif update_option == 4:
                print("You want to update the priority of task...")

                Priority = input("Enter the priority which you want to change: ").strip().lower()

                if Priority != "":
                    try:
                        ID = int(input("Enter the task ID: "))

                        updated_priority = input("Enter the updated priority: ").strip().lower()

                        if updated_priority != "":
                            found = False

                            for item in tasks:
                                if item["priority"].lower() == Priority and item["id"] == ID:
                                    
                                    found = True

                                    item["priority"] = updated_priority
                                    save_tasks()
                                    print(item)
                                    print("priority updated Successfully.")
                                    break

                            if not found:
                                print("No task found with this priority and this ID.")

                        else:
                            print("Updated priority cannot be empty.")

                        
                    except ValueError:
                        print("Invalid ID, please Enter the valid and numeric ID.")

                else:
                    print("priority cannot be empty, please Enter which priority would you want to change.")




            elif update_option == 5:
                print("You want to update the completion of the task...")

                try:
                    Id = int(input("Enter the id: "))

                    found = False
                    for item in tasks:
                        if item["id"] == Id:
                            print(item)
                            found = True

                            updated_completion = input("Enter the new completion: ").strip().lower()

                            if updated_completion != "":

                                if updated_completion == "true":
                                    updated_completion = True

                                elif updated_completion == "false":
                                    updated_completion = False

                                else:
                                    print("Wrong updated Completion, please Enter True or False.")
                                    break


                                item["completed"] = updated_completion
                                save_tasks()
                                print(item)
                                print("update Completion Successfully.")
                                break

                            
                            else:
                                print("updated completion cannot be empty.")

                        
                    if not found:
                        print("No task found with this Completion.")
                        

                except ValueError:
                    print("Invalid ID, please Enter numeric and valid ID.")


            elif update_option == 6:
                print("You want to update the date of the task...")

                try:
                    Date = input("Enter the date you want to update: ").strip()

                    date = datetime.strptime(Date, "%Y-%m-%d")

                    if Date != date.strftime("%Y-%m-%d"):
                        raise ValueError

                    ID = int(input("Enter the ID: "))

                    updated_date = input("Enter the new date you want to replace with: ").strip()

                    date = datetime.strptime(updated_date, "%Y-%m-%d")

                    if updated_date != date.strftime("%Y-%m-%d"):
                        raise ValueError
                    
                    found = False

                    for item in tasks:
                        if item["due_date"] == Date and item["id"] == ID:
                            found = True


                            item["due_date"] = updated_date
                            save_tasks()
                            print(item)
                            print("update the date successfully.")
                            break



                    if not found:
                        print("No task found with this date, and ID.")


                except ValueError:
                    print("Invalid input. Please enter a valid numeric ID and date in YYYY-MM-DD format.")


        except ValueError:
            print("Invalid update option, please Enter the valid and numeric update option.")




    elif choice == 6:
        print("You want to delete a task...")

        try:
            Id = int(input("Enter the Id: "))

            found = False

            for item in tasks:
                if item["id"] == Id:
                    tasks.remove(item)
                    save_tasks()
                    found = True
                    print("Task remove successfully.")
                    break

            if not found:
                print("No task found with this ID..")

        except ValueError:
            print("Invalid ID, please Enter the valid and numeric ID.")




    elif choice == 7:
        print("You want to mark the task as completed...")


        try:
            ID = int(input("Enter the ID: "))


            new_completion = input("Enter the new_completion: ").strip().lower()

            if new_completion == "true":
                new_completion = True

            elif new_completion == "false":
                new_completion = False

            else:
                print("Wrong new completion, please Enter the True or False.")
                continue


            found = False
            for item in tasks:
                if item["id"] == ID:
                    print(item)
                    found = True

                    if item["completed"] == new_completion:
                        print("The task already has this status.")
                        break

                    else:
                        item["completed"] = new_completion
                        save_tasks()
                        print(item)
                        print("Task completion mark successfully.")
                        break


            if not found:
                print("No task found with this ID.")

        
        except ValueError:
            print("Invalid ID, please Enter the valid and numeric ID.")




    elif choice == 8:
        print("View pending Task...")


        found = False

        for item in tasks:
            if item["completed"] == False:
                print(item)
                found = True

        if not found:
            print("No task found with pending completion.")



    elif choice == 9:
        print("View Completed Task....")

        found = False

        for item in tasks:
            if item["completed"] == True:
                print(item)
                found = True

        if not found:
            print("No completed tasks found.")




    elif choice == 10:
        print("Exit...")
        print("Thank you for using TO-DO-LIST.")
        break

                    
        


                

                





        


