
######### CODE: 1 #########

#Create a nested dictionary to store courses and their information
course_num = {'CSC101': {'room_num': '3004',
                         'instructor_name': 'Haynes',
                         'meeting_time': '8:00 a.m.'
                        },
              'CSC102': {'room_num': '4501',
                         'instructor_name': 'Alvarado',
                         'meeting_time': '9:00 a.m.'
                        },                                      
              'CSC103': {'room_num': '6755',
                         'instructor_name': 'Rich',
                         'meeting_time': '10:00 a.m.'
                        },
              'NET110': {'room_num': '1244',
                         'instructor_name': 'Burke',
                         'meeting_time': '11:00 a.m.'
                        },
              'COM241': {'room_num': '1411',
                         'instructor_name': 'Lee',
                         'meeting_time': '1:00 p.m.'
                         }
              }
print()
print ('-----> Code 1 Results Start:')


#Display a list of course options
print ('\nList of Available Courses')
for course in course_num:
    print('> ',course)
print()

while True:
    
    #Prompt user for course selection and input entry
    selection = input('Please enter course of interest(or Q to quit): ').strip().upper()
    print()

    #If quit is chosen then exit loop
    if selection == 'Q':
        print('Quiting!\nGoodbye!')
        break

    #Iterate through dictionary to search for election match
    elif selection in course_num:
        details = course_num[selection]

        #Display option selected
        print (f'Course: {selection}')
        print (f'Room Number: {details['room_num']}')
        print (f'Instructor Name: {details['instructor_name']}')
        print (f'Meeting Time: {details['meeting_time']}')
        print()
    else:
        print(f"'{selection}' is not a valid. Please try again.")


print ('Code 1 Results End')


######### CODE: 2 #########

#Create dictionaries to store courses and their information
course_room_num = {'CSC101': '3004',
                   'CSC102': '4501',
                   'CSC103': '6755',
                   'NET110': '1244',
                   'COM241': '1411'
                   }

course_instructor = {'CSC101': 'Haynes',
                     'CSC102': 'Alvarado',
                     'CSC103': 'Rich',
                     'NET110': 'Burke',
                     'COM241': 'Lee'
                   }
                   

course_time = {'CSC101': '8:00 a.m.',
               'CSC102': '9:00 a.m.',
               'CSC103': '10:00 a.m.',
               'NET110': '11:00 a.m.',
               'COM241': '1:00 p.m.'
               }
print()
print ('-----> Code 2 Results Start:')


#Display a list of course options
print ('\nList of Available Courses')
for course in course_room_num :
    print('> ',course)
print()

while True:
    
    #Prompt user for course selection and input entry
    selection = input('Please enter course of interest(or Q to quit): ').strip().upper()
    print()

    #If quit is chosen then exit loop
    if selection == 'Q':
        print('Quitting!\nGoodbye!')
        break

    #Iterate through dictionary to search for election match
    elif selection in course_room_num:
          
    #Display option selected
        print (f'Course: {selection}')
        print (f'Room Number: {course_room_num [selection]}')
        print (f'Instructor Name: {course_instructor [selection]}')
        print (f'Meeting Time: {course_time[selection]}')
        print()
    else:
        print(f"'{selection}' is not valid. Please try again.")


print ('Code 2 Results End')


